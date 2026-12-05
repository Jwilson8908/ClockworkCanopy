import unreal as u,sys,json
from pathlib import Path
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from helpers import *
def call(e,path,x,y):
 f=u.find_object(None,path);assert f,'Missing function '+path
 R.joinpath('last-call').write_text(path)
 return pos(u.CanopyWidgetAuthoring.add_function_call(e.get_graph(),f.get_path_name()),x,y)
P='/Game/ModuleSixMenu/'
instructor=R.joinpath('instructor.txt').read_text().strip()
b=asset(P+'WBP_MainMenu')
if not b:b=u.CanopyWidgetAuthoring.make_main_menu(P+'WBP_MainMenu',instructor)
def own(e,n,x,y):return call(e,cls(b).get_path_name()+':'+n,x,y)
def playanim(e,name,x,y,prev):
 a=get(e,name,x,y+350);n=call(e,'/Script/UMG.UserWidget.PlayAnimation',x+350,y);data(a,n,'InAnimation');val(n,'NumLoopsToPlay',1);val(n,'PlaybackSpeed',1);val(n,'bRestoreState','false');then(prev,n);return n
for name in ['ShowControls','ShowCredits']:fn(b,name)
compile(b)
for name,title,body in [('ShowControls','CONTROLS AND RULES','WASD  Move\nMouse  Look    Space  Jump\nE  Open a nearby workshop door\n\nCollect 3 cells within 120 seconds.\nYou have 3 health points. Avoid steam vents.\nCells: main trail, overlook, workshop.'),('ShowCredits','CREDITS','Created by Jordan Wilson\n\nCourse  GAM 303\n\nInstructor  '+instructor)]:
 e=fn(b,name);prev=None
 for i,(var,text) in enumerate([('InfoTitle',title),('InfoBody',body)]):
  v=get(e,var,i*650,450);st=call(e,'/Script/Engine.KismetTextLibrary.Conv_StringToText',i*650,750);val(st,'InString',text);n=call(e,'/Script/UMG.TextBlock.SetText',i*650+300,0);data(v,n,'self');data(st,n,'InText')
  if prev:then(prev,n)
  else:start(e,n)
  prev=n
 prev=playanim(e,'InfoFadeIn',1400,0,prev)
 comment(e,'Update the information heading and body, then replay InfoFadeIn. The four main buttons stay available while the player reads this panel.',e.list_all_nodes());compile(b)
e=eventgraph(b);clear(e)
ev=B.add_event_override(b,'Construct',u.IntPoint(0,0));anim=playanim(e,'MenuFadeIn',350,0,ev);comment(e,'When the menu is constructed, play the separate MenuFadeIn timeline once to introduce the whole menu.',[ev]+[n for n in e.list_all_nodes() if n!=ev])
for i,(button,fnname) in enumerate([('PlayButton','Play'),('ControlsButton','ShowControls'),('CreditsButton','ShowCredits'),('QuitButton','Quit')]):
 y=850+i*650;ev=u.CanopyWidgetAuthoring.add_button_click(b,button);B.set_node_pos(ev,u.IntPoint(0,y))
 if fnname=='Play':
  n=call(e,'/Script/Engine.GameplayStatics.OpenLevel',400,y);val(n,'LevelName','SteppingStoneSix');then(ev,n);text='Play opens the playable boiler-cell level. Its game mode restores game input and hides the cursor.'
 elif fnname=='Quit':
  pc=call(e,'/Script/Engine.GameplayStatics.GetPlayerController',0,y+300);val(pc,'PlayerIndex',0);n=call(e,'/Script/Engine.KismetSystemLibrary.QuitGame',400,y);data(pc,n,'SpecificPlayer');val(n,'QuitPreference','Quit');then(ev,n);text='Quit ends the game. In Play In Editor it ends the play session; in a standalone build it exits the application.'
 else:
  n=own(e,fnname,400,y);then(ev,n);text=('Controls displays movement, interactions and all game rules.' if fnname=='ShowControls' else 'Credits displays Jordan Wilson, GAM 303 and instructor Joseph Whitworth.')+' The information panel has its own fade animation.'
 if fnname in ['Play','Quit']:
  pin(ev,'then',True).break_pin_links()
  stop=call(e,'/Script/UMG.UserWidget.StopAllAnimations',350,y+220);then(ev,stop)
  flush=call(e,'/Script/UMG.UserWidget.FlushAnimations',650,y+220);then(stop,flush)
  remove=call(e,'/Script/UMG.Widget.RemoveFromParent',950,y+220);then(flush,remove)
  if fnname=='Quit':
   delay=call(e,'/Script/Engine.KismetSystemLibrary.Delay',1000,y+220);val(delay,'Duration',.1);then(remove,delay);then(delay,n)
  else:then(remove,n)
  text+=' Stop animations and detach the menu before leaving it.'
 comment(e,text,[ev,n]+([stop,flush,remove] if fnname in ['Play','Quit'] else [])+([delay] if fnname=='Quit' else []))
u.CanopyWidgetAuthoring.finalize_menu(b);compile(b);u.get_default_object(cls(b)).set_editor_property('bIsFocusable',True);u.EditorAssetLibrary.save_loaded_asset(b)
gm=bp(P+'BP_MainMenuGameMode',u.GameModeBase);e=eventgraph(gm);clear(e);ev=B.add_event_override(gm,'ReceiveBeginPlay',u.IntPoint(0,0))
pc=call(e,'/Script/Engine.GameplayStatics.GetPlayerController',0,500);val(pc,'PlayerIndex',0)
crw=call(e,'/Script/UMG.WidgetBlueprintLibrary.Create',400,0);then(ev,crw);val(crw,'WidgetType',cls(b).get_path_name());data(pc,crw,'OwningPlayer')
add=call(e,'/Script/UMG.UserWidget.AddToViewport',850,0);then(crw,add);data(crw,add,'self')
mode=call(e,'/Script/UMG.WidgetBlueprintLibrary.SetInputMode_UIOnlyEx',1250,0);then(add,mode);data(pc,mode,'PlayerController');data(crw,mode,'InWidgetToFocus')
cur=setv(e,'bShowMouseCursor',1700,0,'/Script/Engine.PlayerController');then(mode,cur);data(pc,cur,'self');val(cur,'bShowMouseCursor','true')
comment(e,'Create the main menu in its own map, add it to the viewport, focus UI input and show the cursor so every button can be used.',e.list_all_nodes());u.CanopyWidgetAuthoring.finalize_menu(gm);compile(gm)
cdo=u.get_default_object(cls(gm));cdo.set_editor_property('default_pawn_class',None);u.EditorAssetLibrary.save_loaded_asset(gm)
(u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/ModuleSixMainMenu') if u.EditorAssetLibrary.does_asset_exist('/Game/Maps/ModuleSixMainMenu') else u.EditorLevelLibrary.new_level('/Game/Maps/ModuleSixMainMenu'));world=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world();world.get_world_settings().set_editor_property('default_game_mode',cls(gm));u.EditorLoadingAndSavingUtils.save_map(world,'/Game/Maps/ModuleSixMainMenu');saved()
R.joinpath('build-result.json').write_text(json.dumps({'success':True,'menu':b.get_path_name(),'map':'/Game/Maps/ModuleSixMainMenu','instructor':instructor,'animations':['MenuFadeIn','InfoFadeIn']}))
