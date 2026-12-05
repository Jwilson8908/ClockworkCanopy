import unreal as u,time,json,traceback,math
from pathlib import Path
R=Path(__file__).resolve().parent
state={'done':False,'checks':[],'started':time.monotonic(),'step':-1}
u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/L_ClockworkCanopy')
u.get_default_object(u.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings')).set_editor_property('bThrottleCPUWhenNotForeground',False)
u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_begin_play()
def check(req,name,ok,detail=''):
 state['checks'].append({'req':req,'check':name,'passed':bool(ok),'detail':detail})
 if not ok:raise AssertionError(req+' '+name+' '+detail)
def save():R.joinpath('regression.json').write_text(json.dumps(state,indent=2))
def move(x,z=95):
 p.stop_jumping();p.character_movement.stop_movement_immediately();p.set_actor_location(u.Vector(x,0,z),False,True)
def reset_health():p.set_editor_property('Health',3);p.set_editor_property('LastHitTime',-100);p.set_editor_property('Dead',False)
def gatehit():return u.SystemLibrary.capsule_trace_single(w,u.Vector(7280,0,95),u.Vector(7520,0,95),34,90,u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[p],u.DrawDebugTrace.NONE)
def begin():
 global w,p,pc,gate,bot,cells,steps,cam
 w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world()
 if not w:return False
 p=u.GameplayStatics.get_player_character(w,0)
 if not p:return False
 pc=u.GameplayStatics.get_player_controller(w,0)
 actors=u.GameplayStatics.get_all_actors_of_class(w,u.Actor);names={a.get_actor_label():a for a in actors}
 gate=names['Six cell arena gate'];bot=names['Maintenance bot 1'];cells=[names[n+' boiler cell '+str(i)] for n in ['Lower','Upper'] for i in [1,2,3]]
 cam=p.get_editor_property('SideCamera')
 for a in actors:
  if a.get_class().get_name()=='BP_MaintenanceBot_C':a.set_editor_property('MinX',a.get_actor_location().x);a.set_editor_property('MaxX',a.get_actor_location().x)
  if a.get_class().get_name()=='BP_BoilerGuardian_C':a.set_editor_property('State',4)
 check('R01','Plane constraint enabled with Y normal',p.character_movement.get_editor_property('constrain_to_plane') and abs(p.character_movement.get_editor_property('plane_constraint_normal').y-1)<.001)
 check('R04','Two-jump limit configured',p.get_editor_property('jump_max_count')==2)
 check('R05','Starts with three HP',p.get_editor_property('Health')==3)
 check('R09','Starts at zero of six unique cells',p.get_editor_property('Cells')==0 and p.get_editor_property('CollectedMask')==0)
 check('R08','Exactly six cells with unique one-hot IDs',len(cells)==6 and sorted(c.get_editor_property('CellMask') for c in cells)==[1,2,4,8,16,32])
 check('R10','Gate physically blocks at zero cells',not gate.get_editor_property('IsOpen') and gatehit() is not None)
 check('R16','Complete map includes fifteen platforms and two raised arena platforms',len([a for a in actors if a.get_folder_path()=='Level/Platforms'])==15 and all(n in names for n in ['Arena left raised platform','Arena right raised platform','Tree junction','Upper A','Lower A','Guardian arena']))
 check('R02','Side camera faces the plane and exposes upcoming landings',abs(cam.get_world_location().x-p.get_actor_location().x)<1 and cam.get_world_location().y>1800 and abs(cam.get_world_rotation().yaw+90)<1)
 top=names['Lower A'].get_actor_location().z+20
 check('R16','Lower route has walking headroom under Upper A',u.SystemLibrary.capsule_trace_single(w,u.Vector(2650,0,top+92),u.Vector(3100,0,top+92),34,90,u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[p],u.DrawDebugTrace.NONE) is None)
 steps=[('right',.6),('left',.6),('plane',.3),('hold_jump',1.8),('double_jump',1.8),('immunity',1.5),('body',.3),('rising',.12),('stomp',1.2)]
 steps += [('cell_'+str(i),.35) for i in [3,4,5,0,1,2]]
 steps += [('gate_six',2),('duplicates',.2),('order_reset',1.8),('lower_first',2),('lower_route',70),('route',110)]
 return True
def start_step(name):
 state['case']=name;state['t0']=time.monotonic();state['flags']={};state['samples']={};state['start_pos']=[p.get_actor_location().x,p.get_actor_location().z]
 if name in ['right','hold_jump','double_jump']:move(-100)
 if name=='plane':state['plane_y']=p.get_actor_location().y
 if name=='immunity':move(-100);reset_health();p.call_method('ReceiveContactDamage');check('R05','First damage removes exactly one HP',p.get_editor_property('Health')==2)
 if name=='body':reset_health();bot.set_actor_location(u.Vector(1080,0,0),False,True);bot.set_editor_property('MinX',1080);bot.set_editor_property('MaxX',1080);move(1010)
 if name=='rising':reset_health();p.set_editor_property('LastHitTime',u.SystemLibrary.get_game_time_in_seconds(w));move(1080,45);p.launch_character(u.Vector(0,0,650),False,True)
 if name=='stomp':reset_health();move(1080,460);p.launch_character(u.Vector(0,0,-200),False,True)
 if name.startswith('cell_'):
  i=int(name.split('_')[1]);state['cell_before']=p.get_editor_property('Cells');loc=cells[i].get_actor_location();move(loc.x,loc.z+65)
 if name=='duplicates':
  for mask in [1,2,4,8,16,32,0,3,64,-1]:p.call_method('RegisterCell',(mask,))
 if name=='order_reset':p.set_editor_property('Cells',0);p.set_editor_property('CollectedMask',0);move(-100)
 if name=='lower_first':
  for i,mask in enumerate([1,2,4,8,16]):p.call_method('RegisterCell',(mask,))
  check('R10','Lower-first award order remains closed at five',p.get_editor_property('Cells')==5 and not gate.get_editor_property('IsOpen'))
  p.call_method('RegisterCell',(32,))
 if name in ['route','lower_route']:
  reset_health();move(2450 if name=='lower_route' else -100);state['route_index']=0;state['route_t0']=time.monotonic();state['route_jump']=None
def update(name,t):
 flags=state['flags'];samples=state['samples'];z=p.get_actor_location().z
 if name in ['right','left','plane']:p.add_movement_input(u.Vector(0,1,0) if name=='plane' else u.Vector(1 if name=='right' else -1,0,0),1,False)
 if name in ['hold_jump','double_jump']:
  samples['max_z']=max(samples.get('max_z',z),z)
  if t>.2 and not flags.get('j1'):p.jump();flags['j1']=True
  if name=='double_jump' and t>.44 and not flags.get('j2'):p.stop_jumping();p.jump();flags['j2']=True
  if name=='double_jump' and t>.54 and not flags.get('j3'):
   samples['count_before_third']=p.get_editor_property('jump_current_count');p.stop_jumping();p.jump();flags['j3']=True
  samples['max_count']=max(samples.get('max_count',0),p.get_editor_property('jump_current_count'))
 if name=='immunity':
  if t>.25 and not flags.get('repeat'):p.call_method('ReceiveContactDamage');check('R05','Damage inside immunity interval is ignored',p.get_editor_property('Health')==2);flags['repeat']=True
  if t>1.2 and not flags.get('after'):p.call_method('ReceiveContactDamage');check('R05','Damage after one second is accepted',p.get_editor_property('Health')==1);flags['after']=True
 if name=='stomp' and not u.SystemLibrary.is_valid(bot):samples['bounce']=max(samples.get('bounce',0),p.get_velocity().z)
 if name in ['route','lower_route']:
  targets=[(1200,0,450),(1950,220,1450),(2450,0,2200),(3000,220,2550),(3900,400,3200),(5000,400,4200),(6100,220,5400),(6900,0,6400),(7750,0,None),(8300,200,7900),(9000,0,8400),(9900,200,9500),(10450,0,10080)]
  if name=='lower_route':targets=[(3000,-160,None),(3900,0,3250),(5000,0,4250),(6100,-160,5250),(6900,0,6450)]
  idx=state['route_index']
  if idx>=len(targets):return True
  tx,tz,jx=targets[idx];loc=p.get_actor_location();foot=loc.z-90
  if abs(loc.x-tx)<80 and abs(foot-tz)<45:
   check('R02','Camera follows '+name+' waypoint '+str(idx+1),abs(cam.get_world_location().x-loc.x)<1 and abs(cam.get_world_location().y-1850)<1);check('R16','Traverse '+name+' waypoint '+str(idx+1),True,'X %.0f, floor %.0f'%(tx,tz));state['route_index']+=1;state['route_jump']=None;state['route_t0']=time.monotonic();return False
  direction=1 if tx>loc.x else -1
  if abs(tx-loc.x)>25:p.add_movement_input(u.Vector(direction,0,0),1,False)
  if jx is not None and loc.x>=jx and state['route_jump'] is None and not p.character_movement.is_falling():p.stop_jumping();p.jump();state['route_jump']=time.monotonic()
  if state['route_jump'] is not None and time.monotonic()-state['route_jump']>.25 and not flags.get('second_'+str(idx)):
   p.stop_jumping();p.jump();flags['second_'+str(idx)]=True
  check('R01','Maintain gameplay plane at route waypoint '+str(idx+1),abs(loc.y)<.1) if abs(loc.y)>.1 else None
  if time.monotonic()-state['route_t0']>9:raise AssertionError('R16 traversal stuck at waypoint %s position %s velocity %s'%(idx+1,loc,p.get_velocity()))
  if p.get_editor_property('Dead'):raise AssertionError('R16 player defeated during normal route traversal: %s HP %s'%(p.get_actor_location(),p.get_editor_property('Health')))
 return False
def end_step(name):
 s=state['samples'];loc=p.get_actor_location()
 if name=='right':check('R01','Movement input travels right',loc.x>50);state['right_x']=loc.x
 if name=='left':check('R01','Movement input travels left',loc.x<state['right_x']-120)
 if name=='plane':check('R01','Depth-directed input cannot leave plane',abs(loc.y-state['plane_y'])<.1)
 if name=='hold_jump':check('R03','One held jump rises and lands without repeating',s['max_z']>210 and s['max_count']<=1 and loc.z<100)
 if name=='double_jump':
  check('R04','Second airborne jump increases height and third is rejected',s['max_count']==2 and s['max_z']>300 and s['count_before_third']==2)
  check('R04','Landing restores jump count',p.get_editor_property('jump_current_count')==0)
 if name=='body':check('R06','Side contact damages player without killing enemy',u.SystemLibrary.is_valid(bot) and p.get_editor_property('Health')==2)
 if name=='rising':check('R06','Rising through head area does not count as stomp',u.SystemLibrary.is_valid(bot))
 if name=='stomp':check('R06','Descending head hit destroys bot and bounces without damage',not u.SystemLibrary.is_valid(bot) and s.get('bounce',0)>100 and p.get_editor_property('Health')==3)
 if name.startswith('cell_'):
  i=int(name.split('_')[1]);check('R08','Overlap consumes unique cell '+str(i+1)+' without interaction input',not u.SystemLibrary.is_valid(cells[i]) and p.get_editor_property('Cells')==state['cell_before']+1,'actor_valid=%s count=%s before=%s mask=%s consumed=%s'%(u.SystemLibrary.is_valid(cells[i]),p.get_editor_property('Cells'),state['cell_before'],p.get_editor_property('CollectedMask'),cells[i].get_editor_property('Consumed') if u.SystemLibrary.is_valid(cells[i]) else 'destroyed'))
  check('R09','Collected and remaining totals reconcile after cell '+str(i+1),0<=p.get_editor_property('Cells')<=6 and 6-p.get_editor_property('Cells')==5-state['cell_before'])
  if p.get_editor_property('Cells')==5:check('R10','Gate remains closed at five',not gate.get_editor_property('IsOpen') and gatehit() is not None)
 if name=='gate_six':
  check('R10','All six progress sockets light',all(gate.get_editor_property('Socket'+str(i)).get_material(0).get_name()=='M_Cell' for i in range(1,7)))
  check('R10','Gate opens and clears player capsule at six',gate.get_editor_property('IsOpen') and gatehit() is None)
 if name=='duplicates':check('R09','Duplicate and invalid cell IDs cannot inflate total',p.get_editor_property('Cells')==6 and p.get_editor_property('CollectedMask')==63)
 if name=='order_reset':check('R10','Fresh zero-cell test fixture relocks gate',not gate.get_editor_property('IsOpen') and gatehit() is not None)
 if name=='lower_first':check('R10','Lower-first six-cell award order also opens gate',p.get_editor_property('Cells')==6 and gate.get_editor_property('IsOpen') and gatehit() is None)
 if name=='lower_route':check('R16','Complete lower route traversal with headroom',state['route_index']==5 and loc.x>6800)
 if name=='route':check('R16','Complete start-to-arena traversal',state['route_index']==13 and loc.x>10100)
def finish():
 save();u.unregister_slate_post_tick_callback(handle);u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_end_play();u.SystemLibrary.execute_console_command(u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(),'QUIT_EDITOR')
def tick(dt):
 if state['done']:return
 try:
  if state['step']==-1:
   if time.monotonic()-state['started']<1 or not begin():return
   state['step']=0;start_step(steps[0][0]);save();return
  name,duration=steps[state['step']];t=time.monotonic()-state['t0'];early=update(name,t)
  if t>=duration or early:
   end_step(name);state['step']+=1
   if state['step']==len(steps):state['done']=True;state['success']=True;finish();return
   start_step(steps[state['step']][0]);save()
 except BaseException:
  state['done']=True;state['success']=False;state['error']=traceback.format_exc();finish()
handle=u.register_slate_post_tick_callback(tick)
