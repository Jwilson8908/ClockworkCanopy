import unreal as u,time,json,traceback
from pathlib import Path
R=Path(__file__).resolve().parent;st={'checks':[],'done':False,'started':time.monotonic()}
u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/L_ClockworkCanopy');u.get_default_object(u.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings')).set_editor_property('bThrottleCPUWhenNotForeground',False);u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_begin_play()
def save():R.joinpath('routes.json').write_text(json.dumps(st,indent=2))
def ck(n,v,detail=''):
 st['checks'].append({'req':'R17','check':n,'passed':bool(v),'detail':str(detail)});save()
 if not v:raise AssertionError(n+' '+str(detail))
def world():return u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world()
def setup():
 global w,p
 w=world();p=u.GameplayStatics.get_player_character(w,0)
 for a in u.GameplayStatics.get_all_actors_of_class(w,u.Actor):
  if a.get_class().get_name()=='BP_MaintenanceBot_C':a.destroy_actor()
  if a.get_class().get_name()=='BP_BoilerGuardian_C':a.set_editor_property('State',4)
def traverse(points,label):
 for i,(x,z,jx) in enumerate(points):
  begin=time.monotonic();jump=None;second=False
  while True:
   loc=p.get_actor_location();foot=loc.z-90;d=1 if x>loc.x else -1
   if abs(loc.x-x)<70 and abs(foot-z)<45:break
   if time.monotonic()-begin>10:raise AssertionError(label+' stuck '+str(i)+' '+str(loc))
   if p.get_editor_property('Dead'):raise AssertionError(label+' fell '+str(loc))
   if abs(loc.x-x)>25:p.add_movement_input(u.Vector(d,0,0),1,False)
   if jx is not None and (loc.x>=jx if d>0 else loc.x<=jx) and jump is None and not p.character_movement.is_falling():p.stop_jumping();p.jump();jump=time.monotonic()
   if jump is not None and time.monotonic()-jump>.25 and not second:p.stop_jumping();p.jump();second=True
   yield 0
  ck(label+' waypoint '+str(i+1),abs(loc.y)<.1 and not p.get_editor_property('Dead'),'X='+str(round(loc.x))+' floor='+str(round(foot)))
safe=[(1200,0,450),(1950,220,1450),(2450,0,2200)]
upper=[(3000,220,2550),(3900,400,3200),(5000,400,4200),(6100,220,5400),(6900,0,6400)]
lower=[(3000,-160,None),(3900,0,3250),(5000,0,4250),(6100,-160,5250),(6900,0,6450)]
lowerback=[(6100,-160,None),(5000,0,5750),(3900,0,4550),(3000,-160,None),(2450,0,2700)]
upperback=[(6100,220,6750),(5000,400,5750),(3900,400,4550),(3000,220,3550),(2450,0,2800)]
def suite():
 while not world() or not u.GameplayStatics.get_player_character(world(),0):yield .1
 setup();yield .3
 for order in ['upper-first','lower-first']:
  yield from traverse(safe,order+' teaching')
  yield from traverse(upper if order=='upper-first' else lower,order+' first route')
  ck(order+' first route collects exactly three cells',p.get_editor_property('Cells')==3,p.get_editor_property('Cells'))
  yield from traverse(lowerback if order=='upper-first' else upperback,order+' other route backwards')
  ck(order+' backtracking finds all six cells',p.get_editor_property('Cells')==6,p.get_editor_property('Cells'))
  yield from traverse(lower,order+' return to gate')
  yield from traverse([(7750,0,None)],order+' through open gate')
  ck(order+' reaches arena approach without falling',p.get_actor_location().x>7650 and p.get_editor_property('Health')==3)
  if order=='upper-first':u.GameplayStatics.open_level(w,'L_ClockworkCanopy');yield 1.5;setup();yield .3
def close(dt):
 if time.monotonic()-st['closed']>2 and world() is None:u.SystemLibrary.execute_console_command(u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(),'QUIT_EDITOR')
def finish():
 st['done']=True;st['success']='error' not in st and all(x['passed'] for x in st['checks']);save();u.unregister_slate_post_tick_callback(handle);u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_end_play();st['closed']=time.monotonic();u.register_slate_post_tick_callback(close)
gen=suite();due=0
def tick(dt):
 global due
 if st['done'] or time.monotonic()<due:return
 try:
  if time.monotonic()-st['started']>240:raise AssertionError('Route timeout')
  due=time.monotonic()+next(gen)
 except StopIteration:finish()
 except:st['error']=traceback.format_exc();finish()
handle=u.register_slate_post_tick_callback(tick)
