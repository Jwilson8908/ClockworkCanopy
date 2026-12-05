import unreal as u,sys,json,traceback
from pathlib import Path
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from helpers import *
original_call=call
def call(e,path,x,y):
 R.joinpath('last-call').write_text(path)
 assert u.find_object(None,path), 'Missing function '+path
 return pos(u.CanopyWidgetAuthoring.add_function_call(e.get_graph(),u.find_object(None,path).get_path_name()),x,y)
P='/Game/SteppingSix/'
M='/Script/Engine.KismetMathLibrary.'
def math(n,e,x,y):return call(e,M+n,x,y)
def own(e,b,n,x,y):return call(e,cls(b).get_path_name()+':'+n,x,y)
def assign(e,n,v,x,y):
 s=setv(e,n,x,y);val(s,n,v);return s
def gate(e,x=300,y=0):
 g=get(e,'RoundState',0,y+300);eq=math('EqualEqual_IntInt',e,x,y+300);data(g,eq,'A');val(eq,'B',0);br=branch(e,x,y);data(eq,br,'Condition');return br
widgets=[]
for name,title,desc in [('WBP_Win','BOILER RESTORED','All three boiler cells recovered before time ran out.'),('WBP_Lose','BOILER SHUTDOWN','Time ran out or your robot lost all health. Try again.')]:
 b=asset(P+name)
 if not b:b=u.CanopyWidgetAuthoring.make_result_widget(P+name,title,desc)
 e=eventgraph(b);clear(e)
 for i,button in enumerate(['RestartButton','QuitButton']):
  ev=u.CanopyWidgetAuthoring.add_button_click(b,button);B.set_node_pos(ev,u.IntPoint(0,i*600))
  # Every button is a real UMG OnClicked event, usable with mouse or keyboard focus.
  if i==0:
   n=call(e,'/Script/Engine.GameplayStatics.OpenLevel',400,0);val(n,'LevelName','SteppingStoneSix');then(ev,n)
   comment(e,'Restart reloads SteppingStoneSix so time, health, objectives, pickups and input all reset together.',[ev,n])
  else:
   pc=call(e,'/Script/Engine.GameplayStatics.GetPlayerController',0,900);val(pc,'PlayerIndex',0)
   n=call(e,'/Script/Engine.KismetSystemLibrary.QuitGame',400,600);data(pc,n,'SpecificPlayer');val(n,'QuitPreference','Quit');then(ev,n)
   comment(e,'Quit ends this game session. In Play In Editor this stops Play; it does not close the editor.',[ev,pc,n])
 compile(b);u.get_default_object(cls(b)).set_editor_property('bIsFocusable',True);u.EditorAssetLibrary.save_loaded_asset(b);widgets.append(b)
gm=bp(P+'BP_TimedBoilerGameMode',u.GameModeBase)
for n,t,d in [('Health','int','3'),('Cells','int','0'),('RequiredCells','int','3'),('TimeLimit','real','120'),('TimeRemaining','real','120'),('Deadline','real','120'),('RoundState','int','0'),('LastDamageTime','real','-10')]:variable(gm,n,t,d)
for n in ['Health','Cells','RequiredCells','TimeLimit','TimeRemaining','Deadline','RoundState','LastDamageTime']:B.set_blueprint_variable_instance_editable(gm,n,True)
for n in ['MonitorRound','RegisterCell','ReceiveSteamDamage','ShowWin','ShowLose']:fn(gm,n)
compile(gm)
# One authoritative state: 0 playing, 1 won, 2 lost. End screens cannot overlap.
for name,idx,state in [('ShowWin',0,1),('ShowLose',1,2)]:
 e=fn(gm,name);br=gate(e);start(e,br);s=assign(e,'RoundState',state,600,0);wire(br,'then',s,'execute')
 pc=call(e,'/Script/Engine.GameplayStatics.GetPlayerController',600,450);val(pc,'PlayerIndex',0)
 crw=call(e,'/Script/UMG.WidgetBlueprintLibrary.Create',950,0);then(s,crw);val(crw,'WidgetType',cls(widgets[idx]).get_path_name());data(pc,crw,'OwningPlayer')
 add=call(e,'/Script/UMG.UserWidget.AddToViewport',1300,0);then(crw,add);data(crw,add,'self');val(add,'ZOrder',100)
 mode=call(e,'/Script/UMG.WidgetBlueprintLibrary.SetInputMode_UIOnlyEx',1650,0);then(add,mode);data(pc,mode,'PlayerController');data(crw,mode,'InWidgetToFocus')
 cursor=setv(e,'bShowMouseCursor',2050,0,'/Script/Engine.PlayerController');then(mode,cursor);data(pc,cursor,'self');val(cursor,'bShowMouseCursor','true')
 pawn=call(e,'/Script/Engine.GameplayStatics.GetPlayerPawn',1650,650);val(pawn,'PlayerIndex',0)
 stop=call(e,'/Script/Engine.Actor.DisableInput',2400,0);then(cursor,stop);data(pawn,stop,'self');data(pc,stop,'PlayerController')
 comment(e,'Finish the round exactly once, display the result widget, release the mouse for Restart and Quit, and disable gameplay input.',e.list_all_nodes());compile(gm)
e=fn(gm,'MonitorRound');br=gate(e);start(e,br)
now=call(e,'/Script/Engine.KismetSystemLibrary.GetGameTimeInSeconds',600,600);deadline=get(e,'Deadline',600,350);sub=math('Subtract_DoubleDouble',e,900,350);data(deadline,sub,'A');data(now,sub,'B')
cl=math('FMax',e,1150,350);data(sub,cl,'A');val(cl,'B',0)
s=setv(e,'TimeRemaining',1400,0);wire(br,'then',s,'execute');data(cl,s,'TimeRemaining')
hp=get(e,'Health',1400,700);zero=math('LessEqual_IntInt',e,1700,700);data(hp,zero,'A');val(zero,'B',0)
timeup=math('LessEqual_DoubleDouble',e,1700,350);data(sub,timeup,'A');val(timeup,'B',0)
lost=math('BooleanOR',e,2000,350);data(zero,lost,'A');data(timeup,lost,'B');b=branch(e,2300,0);then(s,b);data(lost,b,'Condition')
lose=own(e,gm,'ShowLose',2650,0);wire(b,'then',lose,'execute')
count=get(e,'Cells',2000,900);need=get(e,'RequiredCells',2000,1100);enough=math('GreaterEqual_IntInt',e,2300,900);data(count,enough,'A');data(need,enough,'B')
w=branch(e,2650,600);wire(b,'else',w,'execute');data(enough,w,'Condition');win=own(e,gm,'ShowWin',3000,600);wire(w,'then',win,'execute')
comment(e,'Use the world clock for the deadline. At the exact deadline or zero HP, lose takes priority. Otherwise all three objectives produce a win.',e.list_all_nodes());compile(gm)
e=fn(gm,'RegisterCell');br=gate(e);start(e,br)
# Refresh the timer before awarding a cell, so collecting after the deadline cannot win.
monitor=own(e,gm,'MonitorRound',600,0);wire(br,'then',monitor,'execute');b2=gate(e,1000,0);then(monitor,b2)
c=get(e,'Cells',1000,650);add=math('Add_IntInt',e,1350,650);data(c,add,'A');val(add,'B',1);sv=setv(e,'Cells',1400,0);wire(b2,'then',sv,'execute');data(add,sv,'Cells');check=own(e,gm,'MonitorRound',1800,0);then(sv,check)
comment(e,'Award one boiler cell only while the round remains active, then immediately check whether every objective is complete.',e.list_all_nodes());compile(gm)
e=fn(gm,'ReceiveSteamDamage');br=gate(e);start(e,br)
now=call(e,'/Script/Engine.KismetSystemLibrary.GetGameTimeInSeconds',600,400);last=get(e,'LastDamageTime',600,650);diff=math('Subtract_DoubleDouble',e,900,400);data(now,diff,'A');data(last,diff,'B');ready=math('GreaterEqual_DoubleDouble',e,1200,400);data(diff,ready,'A');val(ready,'B',1)
b=branch(e,1500,0);wire(br,'then',b,'execute');data(ready,b,'Condition');stamp=setv(e,'LastDamageTime',1800,0);wire(b,'then',stamp,'execute');data(now,stamp,'LastDamageTime')
hp=get(e,'Health',1500,850);sub=math('Subtract_IntInt',e,1800,850);data(hp,sub,'A');val(sub,'B',1);s=setv(e,'Health',2150,0);then(stamp,s);data(sub,s,'Health');m=own(e,gm,'MonitorRound',2500,0);then(s,m)
comment(e,'Steam costs one HP at most once per second. MonitorRound displays Lose immediately when HP reaches zero.',e.list_all_nodes());compile(gm)
e=eventgraph(gm);clear(e);ev=B.add_event_override(gm,'ReceiveBeginPlay',u.IntPoint(0,0))
now=call(e,'/Script/Engine.KismetSystemLibrary.GetGameTimeInSeconds',0,450);limit=get(e,'TimeLimit',0,700);add=math('Add_DoubleDouble',e,350,450);data(now,add,'A');data(limit,add,'B');s=setv(e,'Deadline',400,0);then(ev,s);data(add,s,'Deadline');t=timer(e,'MonitorRound',.1,800,0);then(s,t)
pc=call(e,'/Script/Engine.GameplayStatics.GetPlayerController',800,500);val(pc,'PlayerIndex',0);mode=call(e,'/Script/UMG.WidgetBlueprintLibrary.SetInputMode_GameOnly',1200,0);then(t,mode);data(pc,mode,'PlayerController');cur=setv(e,'bShowMouseCursor',1600,0,'/Script/Engine.PlayerController');then(mode,cur);data(pc,cur,'self');val(cur,'bShowMouseCursor','false')
comment(e,'A fresh round starts with three HP, zero of three cells and 120 seconds. Restart reloads this same initialization.',e.list_all_nodes());compile(gm)
# Small actors use range checks against the player, so a pickup awards once and destroys itself.
for name,fnname,is_cell in [('BP_BoilerCell','RegisterCell',True),('BP_SteamHazard','ReceiveSteamDamage',False)]:
 b=bp(P+name);h,c=mesh(b,'Body','Cylinder',(0,0,0),(.5,.5,.8) if is_cell else (2.2,2.2,.35),root=True,material='M_Brass');c.set_collision_profile_name('NoCollision')
 c.set_material(0,asset('/Game/OutdoorBlockout/Materials/M_Light' if is_cell else '/Game/OutdoorBlockout/Materials/M_Teal'))
 variable(b,'Consumed','bool','false');e=fn(b,'CheckPlayer');p=call(e,'/Script/Engine.GameplayStatics.GetPlayerPawn',0,450);val(p,'PlayerIndex',0);dist=call(e,'/Script/Engine.Actor.GetDistanceTo',300,450);data(p,dist,'OtherActor');near=math('LessEqual_DoubleDouble',e,650,450);data(dist,near,'A');val(near,'B',145 if is_cell else 190)
 br=branch(e,900,0);start(e,br);data(near,br,'Condition');g=call(e,'/Script/Engine.GameplayStatics.GetGameMode',900,700);ca=cast(e,gm,1250,0);wire(br,'then',ca,'execute');data(g,ca,'Object');award=own(e,gm,fnname,1600,0);then(ca,award);cr(ca,award,'self')
 if is_cell:
  destroy=call(e,'/Script/Engine.Actor.K2_DestroyActor',2000,0);then(award,destroy)
 comment(e,'Collect the nearby boiler cell once and destroy it.' if is_cell else 'A visible steam vent deals damage while nearby; the game mode enforces the immunity interval and active-round guard.',e.list_all_nodes());compile(b)
 e=eventgraph(b);clear(e);ev=B.add_event_override(b,'ReceiveBeginPlay',u.IntPoint(0,0));t=timer(e,'CheckPlayer',.1,400,0);then(ev,t);comment(e,'Check player proximity ten times per second without per-frame Tick.',e.list_all_nodes());compile(b)
# Compact gameplay feedback keeps timer, health and remaining objectives visible.
hud=bp(P+'BP_BoilerHUD',u.HUD);e=eventgraph(hud);clear(e);ev=B.add_event_override(hud,'ReceiveDrawHUD',u.IntPoint(0,0));g=call(e,'/Script/Engine.GameplayStatics.GetGameMode',0,450);ca=cast(e,gm,350,0);then(ev,ca);data(g,ca,'Object');prev=ca
for i,(label,var,kind,suffix) in enumerate([('BOILER CELLS  ','Cells','int',' / 3'),('HEALTH  ','Health','int',' / 3'),('TIME  ','TimeRemaining','real',' seconds')]):
 y=500+i*450;v=get(e,var,350,y,cls(gm).get_path_name());cr(ca,v,'self')
 if kind=='real':
  ceil=math('FCeil',e,650,y);data(v,ceil,'A');v=ceil
 st=call(e,'/Script/Engine.KismetStringLibrary.Conv_IntToString',950,y);data(v,st,'InInt');pre=call(e,'/Script/Engine.KismetStringLibrary.Concat_StrStr',1250,y);val(pre,'A',label);data(st,pre,'B');post=call(e,'/Script/Engine.KismetStringLibrary.Concat_StrStr',1550,y);data(pre,post,'A');val(post,'B',suffix)
 draw=call(e,'/Script/Engine.HUD.DrawText',1950+i*400,0);then(prev,draw);data(post,draw,'Text');val(draw,'ScreenX',28);val(draw,'ScreenY',24+i*30);val(draw,'Scale',1.3);val(draw,'TextColor','(R=1,G=.82,B=.5,A=1)');prev=draw
n=call(e,'/Script/Engine.HUD.DrawText',3300,0);then(prev,n);val(n,'Text','Collect the 3 glowing boiler cells. Avoid teal steam vents. E opens doors.');val(n,'ScreenX',28);val(n,'ScreenY',125);val(n,'TextColor','(R=1,G=1,B=1,A=1)');comment(e,'Read all feedback from the authoritative game mode: objectives, HP and countdown update during play.',e.list_all_nodes());compile(hud)
cdo=u.get_default_object(cls(gm));cdo.set_editor_property('default_pawn_class',cls(asset('/Game/Player/BP_ClockworkPlayer')));cdo.set_editor_property('hud_class',cls(hud));u.EditorAssetLibrary.save_loaded_asset(gm)
u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/ModuleFiveOutdoorBlockout');world=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world();world.get_world_settings().set_editor_property('default_game_mode',cls(gm));actors=u.get_editor_subsystem(u.EditorActorSubsystem)
for i,loc in enumerate([(-1800,700,70),(-100,-2000,370),(2400,0,70)]):
 a=actors.spawn_actor_from_class(cls(asset(P+'BP_BoilerCell')),u.Vector(*loc));a.set_actor_label('Objective '+str(i+1)+' Boiler Cell');a.set_folder_path('SteppingSix/Objectives')
for i,loc in enumerate([(-900,350,18),(500,-1400,18),(2900,680,18)]):
 a=actors.spawn_actor_from_class(cls(asset(P+'BP_SteamHazard')),u.Vector(*loc));a.set_actor_label('Steam vent '+str(i+1));a.set_folder_path('SteppingSix/Hazards')
u.EditorLoadingAndSavingUtils.save_map(world,'/Game/Maps/SteppingStoneSix');saved();R.joinpath('build-result.json').write_text(json.dumps({'success':True,'widgets':[x.get_path_name() for x in widgets],'map':'/Game/Maps/SteppingStoneSix'}))
