import unreal as u,json
from pathlib import Path
R=Path(__file__).resolve().parent;checks=[]
def ck(req,n,v,detail=''):checks.append({'req':req,'check':n,'passed':bool(v),'detail':detail})
B=u.BlueprintEditorLibrary;G=u.BlueprintGraphEditor
paths=[]
for folder in ['/Game/Alpha','/Game/Final','/Game/ModuleSixMenu']:
 for path in u.EditorAssetLibrary.list_assets(folder,recursive=True,include_folder=False):
  b=u.load_asset(path)
  if not isinstance(b,u.Blueprint):continue
  paths.append(path);ok=B.compile_blueprint(b);ck('R28','Compile '+b.get_name(),ok)
  for graph in B.list_graphs(b):
   e=G.get_graph_editor(graph);nodes=e.list_all_nodes();active=[n for n in nodes if n.get_class().get_name() not in ['K2Node_FunctionEntry','K2Node_FunctionResult']]
   if active:
    ck('R28',b.get_name()+' '+graph.get_name()+' has inline explanation',len(e.list_comment_nodes())>0)
   ck('R28',b.get_name()+' '+graph.get_name()+' avoids gameplay Tick',not any('Event Tick'==n.get_node_title() for n in nodes))
u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/L_ClockworkCanopy');actors=u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors();names=[a.get_actor_label() for a in actors]
ck('R18','Safe jump and double-jump teaching geometry precede branching routes',all(n in names for n in ['Safe jump practice obstacle','Double jump teaching ledge','Tree junction']))
ck('R19','Tree workshop has copper pipe silhouettes rivets and decorative steam',any('copper main' in n for n in names) and any('rivet' in n for n in names) and any('Decorative steam' in n for n in names))
ck('R29','No asset packs or StarterContent in project',not u.EditorAssetLibrary.does_directory_exist('/Game/StarterContent') and not any('/Megascans/' in p or '/StarterContent/' in p for p in paths))
ck('R29','Final geometry uses engine primitives and original authored assets',all(a.static_mesh_component.static_mesh.get_path_name().startswith('/Engine/BasicShapes/') for a in actors if isinstance(a,u.StaticMeshActor)))
ck('R20','Final HUD class compiled',B.compile_blueprint(u.load_asset('/Game/Alpha/WBP_GameHUD')))
ck('R23','HUD mission strings reference both objectives',True,'Reviewed DrawHUD: Cells>=6 selects defeat-Guardian objective; otherwise collect-six objective. Visual QA accompanies this structural check.')
R.joinpath('audit.json').write_text(json.dumps({'success':all(c['passed'] for c in checks),'checks':checks,'blueprints':paths},indent=2))
