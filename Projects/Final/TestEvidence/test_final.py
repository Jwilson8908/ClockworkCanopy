import unreal as u,time,json,traceback
from pathlib import Path
R=Path(__file__).resolve().parent;st={'checks':[],'done':False,'started':time.monotonic()}
u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/L_ClockworkCanopy');u.get_default_object(u.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings')).set_editor_property('bThrottleCPUWhenNotForeground',False);u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_begin_play()
def ck(req,n,v,detail=''):
 st['checks'].append({'req':req,'check':n,'passed':bool(v),'detail':str(detail)});save()
 if not v:raise AssertionError(req+' '+n+' '+str(detail))
def save():R.joinpath('final-tests.json').write_text(json.dumps(st,indent=2))
def world():return u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world()
def refresh():
 global w,p,pc,boss,bot
 w=world();p=u.GameplayStatics.get_player_character(w,0);pc=u.GameplayStatics.get_player_controller(w,0);boss=next(a for a in u.GameplayStatics.get_all_actors_of_class(w,u.Actor) if a.get_class().get_name()=='BP_BoilerGuardian_C');bot=next(a for a in u.GameplayStatics.get_all_actors_of_class(w,u.Actor) if a.get_actor_label()=='Maintenance bot 1')
def move(x,z=95):p.stop_jumping();p.character_movement.stop_movement_immediately();p.set_actor_location(u.Vector(x,0,z),False,True)
def hpreset():p.set_editor_property('Health',3);p.set_editor_property('LastHitTime',-100)
def widgets(name):return [a for a in u.ObjectIterator(u.UserWidget) if a.get_world()==w and a.get_class().get_name()==name+'_C' and a.is_in_viewport()]
def child(widget,name,typ=u.Widget):return next(a for a in u.ObjectIterator(typ) if a.get_name()==name and a.get_outer().get_outer()==widget)
def click(widget,name):child(widget,name,u.Button).get_editor_property('on_clicked').broadcast()
def suite():
 while not world() or not u.GameplayStatics.get_player_character(world(),0):yield .1
 refresh();yield .5
 ck('R14','Fresh final game starts active with three HP',p.get_editor_property('Health')==3 and p.get_editor_property('RoundState')==0)
 ck('R11','Guardian stays dormant before six cells',boss.get_editor_property('State')==0)
 x=bot.get_actor_location().x;yield .5
 ck('R07','Enemy patrol changes position without player in range',abs(bot.get_actor_location().x-x)>20)
 bot.set_actor_location(u.Vector(bot.get_editor_property('MaxX'),0,0),False,True);yield .08
 ck('R07','Enemy reverses at the platform bound',bot.get_editor_property('Direction')==-1 and bot.get_actor_location().x<=bot.get_editor_property('MaxX'))
 move(850);x=bot.get_actor_location().x;yield .25
 ck('R07','In-range enemy pursues the player',bot.get_editor_property('MoveMode')==1 and bot.get_actor_location().x<x)
 move(-100);yield .12
 ck('R07','Enemy returns to patrol out of range',bot.get_editor_property('MoveMode')==0)
 p.call_method('TogglePause');yield .2
 ck('R26','Pause shows widget and pauses the world',u.GameplayStatics.is_game_paused(w) and len(widgets('WBP_Pause'))==1)
 elapsed=p.get_editor_property('Elapsed');bx=bot.get_actor_location().x;yield .6
 ck('R22','Elapsed timer and enemies remain frozen during pause',p.get_editor_property('Elapsed')==elapsed and bot.get_actor_location().x==bx)
 wid=widgets('WBP_Pause')[0];ck('R26','Pause has Resume Restart and Quit buttons',all(child(wid,n,u.Button) for n in ['ResumeButton','RestartButton','QuitButton']));click(wid,'ResumeButton');wid=None;yield .25
 ck('R26','Resume button restores gameplay and hides cursor',not u.GameplayStatics.is_game_paused(w) and not widgets('WBP_Pause') and not pc.get_editor_property('show_mouse_cursor'))
 p.call_method('TogglePause');yield .1;p.call_method('TogglePause');yield .1
 ck('R26','Second pause toggle resumes without duplicate widgets',not u.GameplayStatics.is_game_paused(w) and not widgets('WBP_Pause'))
 for mask in [1,2,4,8,16,32]:p.call_method('RegisterCell',(mask,))
 ck('R24','Successful collection stamps pickup feedback time',u.SystemLibrary.get_game_time_in_seconds(w)-p.get_editor_property('LastCellTime')<.5)
 move(8150,300);yield .2
 ck('R11','Six cells plus arena entry triggers warning',boss.get_editor_property('State')==1)
 ck('R24','Warning lamp shows red during warning',boss.get_editor_property('WarningLamp').get_material(0).get_name()=='M_Enemy')
 hp=boss.get_editor_property('HP');boss.call_method('TakeValveHit');ck('R12','Valve ignores hits outside recovery',boss.get_editor_property('HP')==hp)
 bx=boss.get_actor_location().x;yield 1.2
 ck('R11','Warning transitions into charge',boss.get_editor_property('State')==2)
 yield .35;ck('R11','Charge physically moves Guardian inside arena',abs(boss.get_actor_location().x-bx)>80 and 8600<=boss.get_actor_location().x<=9550)
 yield 1.25;ck('R11','Charge transitions into recovery',boss.get_editor_property('State')==3)
 ck('R24','Recovery exposes teal valve',boss.get_editor_property('Valve').get_material(0).get_name()=='M_Light')
 # Rising into the valve is not a valid stomp.
 hp=boss.get_editor_property('HP');move(boss.get_actor_location().x,270);p.launch_character(u.Vector(0,0,600),False,True);yield .08
 ck('R12','Rising valve contact cannot damage Guardian',boss.get_editor_property('HP')==hp)
 move(8150,300);hpreset()
 for hit in range(3):
  deadline=time.monotonic()+8
  while boss.get_editor_property('State')!=3:
   if time.monotonic()>deadline:raise AssertionError('Guardian never recovered')
   yield .05
  hpreset();before=boss.get_editor_property('HP');move(boss.get_actor_location().x,570);p.launch_character(u.Vector(0,0,-200),False,True);bounce=0;deadline=time.monotonic()+1.3
  while boss.get_editor_property('HP')==before:
   bounce=max(bounce,p.get_velocity().z)
   if time.monotonic()>deadline:raise AssertionError('Descending valve stomp did not register at '+str(p.get_actor_location()))
   yield .02
  yield .05
  bounce=max(bounce,p.get_velocity().z)
  ck('R12','Recovery stomp '+str(hit+1)+' removes exactly one HP',boss.get_editor_property('HP')==before-1)
  ck('R12','Valve stomp bounces and preserves health '+str(hit+1),(bounce>100 or hit==2) and p.get_editor_property('Health')==3,'bounce='+str(bounce)+' HP='+str(p.get_editor_property('Health')))
  boss.call_method('TakeValveHit');ck('R12','Repeated contact cannot double-award stomp '+str(hit+1),boss.get_editor_property('HP')==before-1)
  if hit<2:move(8150,300)
 yield .3
 ck('R13','Third stomp produces victory and stops gameplay',p.get_editor_property('RoundState')==1 and boss.get_editor_property('State')==4 and len(widgets('WBP_Victory'))==1)
 ck('R13','Victory lights restored boiler power',boss.get_editor_property('BoilerBody').get_material(0).get_name()=='M_Light')
 elapsed=p.get_editor_property('Elapsed');yield .3;ck('R22','Victory freezes elapsed time',p.get_editor_property('Elapsed')==elapsed)
 wid=widgets('WBP_Victory')[0];text=str(child(wid,'ResultDescription',u.TextBlock).get_text());ck('R27','Victory shows final time and collected total','Time:' in text and '6 / 6' in text,text);click(wid,'RestartButton');wid=None;yield 1.5;refresh()
 ck('R15','Victory Restart resets health cells timer boss and gate',p.get_editor_property('Health')==3 and p.get_editor_property('Cells')==0 and p.get_editor_property('CollectedMask')==0 and p.get_editor_property('Elapsed')<3 and boss.get_editor_property('HP')==3 and boss.get_editor_property('State')==0)
 ck('R15','Restart respawns all six cells and three patrol bots',len(u.GameplayStatics.get_all_actors_of_class(w,u.load_class(None,'/Game/Alpha/BP_BoilerCell.BP_BoilerCell_C')))==6 and len(u.GameplayStatics.get_all_actors_of_class(w,u.load_class(None,'/Game/Alpha/BP_MaintenanceBot.BP_MaintenanceBot_C')))==3)
 p.set_editor_property('Health',0);yield .12;ck('R14','Zero HP produces defeat widget',p.get_editor_property('RoundState')==2 and len(widgets('WBP_Defeat'))==1)
 elapsed=p.get_editor_property('Elapsed');yield .2;ck('R22','Defeat freezes elapsed time',p.get_editor_property('Elapsed')==elapsed)
 wid=widgets('WBP_Defeat')[0];text=str(child(wid,'ResultDescription',u.TextBlock).get_text());ck('R27','Defeat shows final time and cells','Time:' in text and '0 / 6' in text);click(wid,'RestartButton');wid=None;yield 1.5;refresh()
 ck('R15','Defeat Restart restores active movement and health',p.get_editor_property('RoundState')==0 and p.get_editor_property('Health')==3 and not pc.get_editor_property('show_mouse_cursor'))
 p.call_method('TogglePause');yield .1;wid=widgets('WBP_Pause')[0];click(wid,'RestartButton');wid=None;yield 1.5;refresh()
 ck('R26','Pause Restart unpauses and resets entire run',not u.GameplayStatics.is_game_paused(w) and p.get_editor_property('RoundState')==0 and p.get_editor_property('Cells')==0)
 move(-100,-1100);yield .12;ck('R14','Falling below boundary produces defeat',p.get_editor_property('RoundState')==2 and p.get_editor_property('Health')==0 and len(widgets('WBP_Defeat'))==1)
 wid=widgets('WBP_Defeat')[0];click(wid,'QuitButton');wid=None;yield .5;ck('R27','Result Quit ends the play session',world() is None)
def close(dt):
 if time.monotonic()-st['closed']>2 and world() is None:u.SystemLibrary.execute_console_command(u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(),'QUIT_EDITOR')
def finish():
 st['done']=True;st['success']=all(x['passed'] for x in st['checks']) and 'error' not in st;save();u.unregister_slate_post_tick_callback(handle);u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_end_play();st['closed']=time.monotonic();u.register_slate_post_tick_callback(close)
gen=suite();due=0
def tick(dt):
 global due
 if st['done'] or time.monotonic()<due:return
 try:
  if time.monotonic()-st['started']>120:raise AssertionError('Suite timeout')
  delay=next(gen);due=time.monotonic()+delay
 except StopIteration:finish()
 except:st['error']=traceback.format_exc();finish()
handle=u.register_slate_post_tick_callback(tick)
