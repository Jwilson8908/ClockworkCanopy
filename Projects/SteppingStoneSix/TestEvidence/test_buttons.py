import unreal as u,time,json,traceback
from pathlib import Path
R=Path(__file__).resolve().parent;st={'checks':[],'step':0,'last':time.monotonic(),'done':False}
u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/SteppingStoneSix');u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_begin_play()
def ck(n,v):
 st['checks'].append({'check':n,'passed':bool(v)})
 if not v:raise AssertionError(n)
def ws(w,path):return [x for x in u.ObjectIterator(u.UserWidget) if x.get_world()==w and x.get_class()==u.load_class(None,path) and x.is_in_viewport()]
def bt(widget,name):return next(x for x in u.ObjectIterator(u.Button) if x.get_name()==name and x.get_outer().get_outer()==widget)
def end():
 R.joinpath('buttons.json').write_text(json.dumps(st,indent=2));u.unregister_slate_post_tick_callback(handle);u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_end_play();close_handle=u.register_slate_post_tick_callback(close_editor)
def close_editor(dt):
 if u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world() is None:
  u.SystemLibrary.execute_console_command(u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(),'QUIT_EDITOR')
def tick(dt):
 if st['done'] or time.monotonic()-st['last']<2:return
 st['last']=time.monotonic()
 try:
  s=st['step'];w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world()
  if s==5:
   ck('Quit button ends Play In Editor',w is None);st['success']=True;st['done']=True;end();return
  if not w:return
  gm=u.GameplayStatics.get_game_mode(w)
  if not gm:return
  if s==0:
   for i in range(3):gm.call_method('RegisterCell')
  elif s==1:
   wins=ws(w,'/Game/SteppingSix/WBP_Win.WBP_Win_C');ck('Win result ready for button test',len(wins)==1)
   b=bt(wins[0],'RestartButton');st['delegate_methods']=[x for x in dir(b.get_editor_property('on_clicked')) if not x.startswith('_')]
   b.get_editor_property('on_clicked').broadcast()
  elif s==2:
   ck('Win Restart reloads health objective and timer state',gm.get_editor_property('RoundState')==0 and gm.get_editor_property('Cells')==0 and gm.get_editor_property('Health')==3 and gm.get_editor_property('TimeRemaining')>115)
   ck('Win Restart respawns every objective',len(u.GameplayStatics.get_all_actors_of_class(w,u.load_class(None,'/Game/SteppingSix/BP_BoilerCell.BP_BoilerCell_C')))==3)
   gm.set_editor_property('Health',0);gm.call_method('MonitorRound')
  elif s==3:
   loses=ws(w,'/Game/SteppingSix/WBP_Lose.WBP_Lose_C');ck('Lose result ready for button test',len(loses)==1);bt(loses[0],'RestartButton').get_editor_property('on_clicked').broadcast()
  elif s==4:
   ck('Lose Restart restores gameplay input and fresh round',gm.get_editor_property('Health')==3 and gm.get_editor_property('Cells')==0 and gm.get_editor_property('RoundState')==0 and not u.GameplayStatics.get_player_controller(w,0).get_editor_property('show_mouse_cursor'))
   gm.set_editor_property('Health',0);gm.call_method('MonitorRound');loses=ws(w,'/Game/SteppingSix/WBP_Lose.WBP_Lose_C');bt(loses[0],'QuitButton').get_editor_property('on_clicked').broadcast()
  st['step']+=1
 except:
  st['success']=False;st['done']=True;st['error']=traceback.format_exc();end()
handle=u.register_slate_post_tick_callback(tick)
