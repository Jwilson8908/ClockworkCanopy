import unreal as u,time,json,traceback
from pathlib import Path
R=Path(__file__).resolve().parent;state={'checks':[],'step':-1,'last':time.monotonic(),'done':False}
u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/SteppingStoneSix')
u.get_default_object(u.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings')).set_editor_property('bThrottleCPUWhenNotForeground',False)
u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_begin_play()
def widgets(w,path=None):
 return [x for x in u.ObjectIterator(u.UserWidget) if x.get_world()==w and (path is None or x.get_class()==u.load_class(None,path)) and x.is_in_viewport()]
def button(widget,name):
 return next((b for b in u.ObjectIterator(u.Button) if b.get_name()==name and b.get_outer().get_outer()==widget),None)
def ck(n,v):
 state['checks'].append({'check':n,'passed':bool(v)})
 if not v:raise AssertionError(n)
def finish():
 R.joinpath('tests.json').write_text(json.dumps(state,indent=2));u.unregister_slate_post_tick_callback(handle);u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_end_play();close_handle=u.register_slate_post_tick_callback(close_editor)
def close_editor(dt):
 if u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world() is None:
  u.SystemLibrary.execute_console_command(u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(),'QUIT_EDITOR')
def tick(dt):
 global w,p,gm,pc
 if state['done'] or time.monotonic()-state['last']<1:return
 state['last']=time.monotonic()
 try:
  s=state['step']
  if s==-1:
   w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world()
   if not w:return
   p=u.GameplayStatics.get_player_character(w,0);gm=u.GameplayStatics.get_game_mode(w);pc=u.GameplayStatics.get_player_controller(w,0)
   if not p:return
   ck('Round starts with 3 health and no objectives',gm.get_editor_property('Health')==3 and gm.get_editor_property('Cells')==0 and gm.get_editor_property('RoundState')==0)
   ck('Countdown starts at 120 seconds',115<gm.get_editor_property('TimeRemaining')<=120)
   state['timer0']=gm.get_editor_property('TimeRemaining')
   actors=u.GameplayStatics.get_all_actors_of_class(w,u.Actor);state['actor_count']=len(actors)
   ck('Three objective pickups exist',len(u.GameplayStatics.get_all_actors_of_class(w,u.load_class(None,'/Game/SteppingSix/BP_BoilerCell.BP_BoilerCell_C')))==3)
   ck('Outdoor placeholders include trees rocks bushes',sum(' trunk' in a.get_actor_label() for a in actors)>=14 and sum('Rock ' in a.get_actor_label() for a in actors)>=10 and sum('Foliage cluster' in a.get_actor_label() for a in actors)>=7)
  elif s==0:
   ck('Timer counts down during play',gm.get_editor_property('TimeRemaining')<state['timer0'])
   p.set_actor_location(u.Vector(-1800,700,96),False,True)
  elif s==1:
   ck('First actual pickup increments total',gm.get_editor_property('Cells')==1)
   ck('Collected actor destroys itself',len(u.GameplayStatics.get_all_actors_of_class(w,u.load_class(None,'/Game/SteppingSix/BP_BoilerCell.BP_BoilerCell_C')))==2)
   p.set_actor_location(u.Vector(-100,-2000,396),False,True)
  elif s==2:
   ck('Overlook objective increments once',gm.get_editor_property('Cells')==2)
   p.set_actor_location(u.Vector(2400,0,96),False,True)
  elif s==3:
   ck('All three objectives within time produce win',gm.get_editor_property('RoundState')==1 and gm.get_editor_property('Cells')==3)
   wins=widgets(w,'/Game/SteppingSix/WBP_Win.WBP_Win_C')
   ck('Win widget is displayed with Restart and Quit',len(wins)==1 and button(wins[0],'RestartButton') is not None and button(wins[0],'QuitButton') is not None)
   u.SystemLibrary.execute_console_command(w,'Shot showui filename=win.png')
   ck('Mouse released for result buttons',pc.get_editor_property('show_mouse_cursor'))
   state['endtime']=gm.get_editor_property('TimeRemaining');gm.call_method('ReceiveSteamDamage');gm.call_method('RegisterCell')
  elif s==4:
   ck('Finished round rejects damage and extra awards',gm.get_editor_property('Health')==3 and gm.get_editor_property('Cells')==3 and gm.get_editor_property('TimeRemaining')==state['endtime'])
   # Reset isolated test state to exercise both independent loss conditions.
   for x in widgets(w):x.remove_from_parent()
   gm.set_editor_property('RoundState',0);gm.set_editor_property('Cells',0);gm.set_editor_property('Deadline',u.SystemLibrary.get_game_time_in_seconds(w)-1);gm.call_method('MonitorRound')
  elif s==5:
   ck('Expired timer with incomplete objectives loses',gm.get_editor_property('RoundState')==2)
   losers=widgets(w,'/Game/SteppingSix/WBP_Lose.WBP_Lose_C');ck('Lose widget displays Restart and Quit',len(losers)==1 and button(losers[0],'RestartButton') is not None and button(losers[0],'QuitButton') is not None)
   for x in losers:x.remove_from_parent()
   gm.set_editor_property('RoundState',0);gm.set_editor_property('Health',1);gm.set_editor_property('Deadline',u.SystemLibrary.get_game_time_in_seconds(w)+120);gm.set_editor_property('LastDamageTime',-10);gm.call_method('ReceiveSteamDamage')
  elif s==6:
   u.SystemLibrary.execute_console_command(w,'Shot showui filename=lose.png')
   ck('Zero health independently produces lose',gm.get_editor_property('Health')==0 and gm.get_editor_property('RoundState')==2)
   state['success']=True;state['done']=True;finish();return
  state['step']+=1
 except:
  state['success']=False;state['done']=True;state['error']=traceback.format_exc();finish()
handle=u.register_slate_post_tick_callback(tick)
