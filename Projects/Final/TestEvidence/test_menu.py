import unreal as u,time,json,traceback
from pathlib import Path
R=Path(__file__).resolve().parent;st={'checks':[],'step':-1,'last':time.monotonic(),'start':time.monotonic(),'done':False}
u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/ModuleSixMainMenu');u.get_default_object(u.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings')).set_editor_property('bThrottleCPUWhenNotForeground',False);u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_begin_play()
def ck(n,v):
 st['checks'].append({'check':n,'passed':bool(v)});R.joinpath('menu-tests.json').write_text(json.dumps(st,indent=2))
 if not v:raise AssertionError(n)
def child(name,typ=u.Widget):return next(x for x in u.ObjectIterator(typ) if x.get_name()==name and x.get_outer().get_outer()==menu)
def click(name):child(name,u.Button).get_editor_property('on_clicked').broadcast()
def close_editor(dt):
 if time.monotonic()-st.get('close_start',time.monotonic())<2:return
 if u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world() is None:u.SystemLibrary.execute_console_command(u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(),'QUIT_EDITOR')
def end():
 st['close_start']=time.monotonic();R.joinpath('menu-tests.json').write_text(json.dumps(st,indent=2));u.unregister_slate_post_tick_callback(handle);u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_end_play();u.register_slate_post_tick_callback(close_editor)
def tick(dt):
 global menu,w
 if st['done']:return
 try:
  if time.monotonic()-st['start']>45:raise AssertionError('Menu test did not complete within 45 seconds')
  w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world();s=st['step']
  if s==-1:
   if not w:return
   ws=[x for x in u.ObjectIterator(u.UserWidget) if x.get_world()==w and x.get_class().get_name()=='WBP_MainMenu_C' and x.is_in_viewport()]
   if not ws:return
   menu=ws[0];st['first_opacity']=child('MenuPanel').get_render_opacity();st['last']=time.monotonic();st['step']=0;return
  if s==0:st['min_opacity']=min(st.get('min_opacity',1),child('MenuPanel').get_render_opacity())
  if s in [1,2]:st['min_info_'+str(s)]=min(st.get('min_info_'+str(s),1),child('InfoPanel').get_render_opacity())
  if time.monotonic()-st['last']<1.2:return
  if s in [0,1,2] and child('MenuPanel' if s==0 else 'InfoPanel').get_render_opacity()<.95 and time.monotonic()-st['last']<8:return
  st['last']=time.monotonic()
  if s==0:
   ck('Main menu displays all four required buttons',all(child(n,u.Button).get_is_enabled() for n in ['PlayButton','ControlsButton','CreditsButton','QuitButton']))
   ck('Main menu uses visible cursor and UI input',u.GameplayStatics.get_player_controller(w,0).get_editor_property('show_mouse_cursor'))
   ck('Menu entrance animation fades from transparent to opaque',st.get('min_opacity',1)<.5 and child('MenuPanel').get_render_opacity()>.95)
   u.SystemLibrary.execute_console_command(w,'Shot showui filename=/Users/jojo/Documents/Codex/2026-10-20/c/work/final/menu.png');click('ControlsButton');st['info_start']=child('InfoPanel').get_render_opacity()
  elif s==1:
   st['info_end']=child('InfoPanel').get_render_opacity();st['info_anim']=str(menu.get_editor_property('InfoFadeIn'));st['main_anim']=str(menu.get_editor_property('MenuFadeIn'));st['info_time']=menu.get_animation_current_time(menu.get_editor_property('InfoFadeIn'));st['info_playing']=menu.is_animation_playing(menu.get_editor_property('InfoFadeIn'));text=str(child('InfoBody',u.TextBlock).get_text());ck('Controls includes movement jump interaction and game rules',all(x in text for x in ['A/D','Space','6 boiler','Guardian','3 health']))
   ck('Controls uses the separate information animation',st.get('min_info_1',1)<.5 and child('InfoPanel').get_render_opacity()>.95 and menu.get_editor_property('InfoFadeIn')!=menu.get_editor_property('MenuFadeIn'))
   u.SystemLibrary.execute_console_command(w,'Shot showui filename=/Users/jojo/Documents/Codex/2026-10-20/c/work/final/controls.png');click('CreditsButton')
  elif s==2:
   text=str(child('InfoBody',u.TextBlock).get_text());ck('Credits lists Jordan Wilson GAM 303 and Joseph Whitworth',all(x in text for x in ['Jordan Wilson','GAM 303','Joseph Whitworth']))
   ck('Information fade replays and completes after Credits click',st.get('min_info_2',1)<.5 and child('InfoPanel').get_render_opacity()>.95)
   u.SystemLibrary.execute_console_command(w,'Shot showui filename=/Users/jojo/Documents/Codex/2026-10-20/c/work/final/credits.png');click('PlayButton')
  elif s==3:
   if not w:return
   gm=u.GameplayStatics.get_game_mode(w);ck('Play opens the actual playable boiler-cell level',gm.get_class().get_name()=='BP_ClockworkGameMode_C')
   ck('Play restores mouse-look input and hides menu cursor',not u.GameplayStatics.get_player_controller(w,0).get_editor_property('show_mouse_cursor'))
   u.GameplayStatics.open_level(w,'ModuleSixMainMenu')
  elif s==4:
   if not w:return
   ws=[x for x in u.ObjectIterator(u.UserWidget) if x.get_world()==w and x.get_class().get_name()=='WBP_MainMenu_C' and x.is_in_viewport()]
   if not ws:return
   menu=ws[0];click('QuitButton');menu=None
  elif s==5:
   ck('Quit button ends the game session',w is None);st['success']=True;st['done']=True;end();return
  st['step']+=1
 except:
  st['success']=False;st['done']=True;st['error']=traceback.format_exc();end()
handle=u.register_slate_post_tick_callback(tick)
