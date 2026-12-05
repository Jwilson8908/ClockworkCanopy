import unreal as u
B=u.BlueprintEditorLibrary; G=u.BlueprintGraphEditor
A=u.AssetToolsHelpers.get_asset_tools()
def asset(path): return u.load_asset(path)
def cls(bp): return bp.generated_class()
def eventgraph(bp): return G.get_graph_editor(B.find_event_graph(bp))
def func(bp,name,inputs=None):
 g=B.find_graph(bp,name)
 e=G.get_graph_editor(g) if g else G.create_and_edit_function_graph(bp,name)
 if inputs:
  for n,t in inputs: e.add_graph_input_parameter(n,t)
 e.set_function_is_public()
 return e

def pos(n,x,y):
 assert n is not None, 'Missing node'
 B.set_node_pos(n,u.IntPoint(x,y));return n

def call(e,path,x,y): return pos(e.add_call_function_node(path),x,y)
def get(e,name,x,y,owner=''): return pos(e.add_get_member_variable_node(name,owner),x,y)
def setv(e,name,x,y,owner=''): return pos(e.add_set_member_variable_node(name,owner),x,y)
def branch(e,x,y): return pos(e.add_branch_node(),x,y)
def pin(n,name,out=False):
 p=B.find_output_pin(n,name) if out else B.find_input_pin(n,name)
 if not p.is_valid():
  raise RuntimeError('Missing pin %s on %s; pins: %s'%(name,n.get_node_title(),[(str(p.get_pin_name()),str(p.get_pin_direction())) for p in n.list_all_pins()]))
 return p

def wire(a,ap,b,bp):
 assert pin(a,ap,True).try_create_connection(pin(b,bp)), 'Cannot connect %s.%s -> %s.%s'%(a.get_node_title(),ap,b.get_node_title(),bp)

def then(a,b):
 assert B.find_then_pin(a).try_create_connection(B.find_execute_pin(b)), 'Exec connect failed'

def start(e,n): assert e.find_graph_entry_pin().try_create_connection(n.find_execute_pin())
def val(n,p,v):
 assert pin(n,p).set_pin_value(str(v)), 'Invalid default %s=%s on %s'%(p,v,n.get_node_title())
def ret(n):return n.find_result_pin()
def data(a,b,p): assert ret(a).try_create_connection(pin(b,p))
def menu(e,contains,x,y):
 names=[str(n) for n in e.list_available_nodes([]) if contains.lower() in str(n).lower()]
 assert len(names)==1, '%s matches %s'%(contains,names[:30])
 return pos(e.create_node_from_name(names[0],u.Vector2D(x,y),[]),x,y)
def comment(e,text,nodes): e.add_comment_to_nodes(text,nodes,70)
def compile(bp):
 ok=B.compile_blueprint(bp)
 if not ok:
  for g in B.list_graphs(bp):
   ed=G.get_graph_editor(g)
   for n in ed.list_nodes_with_errors(): print('NODE_ERROR',bp.get_name(),n.get_node_title(),n.get_name())
  raise RuntimeError('Compile failed '+bp.get_name())
 u.EditorAssetLibrary.save_loaded_asset(bp)
def saved():u.EditorAssetLibrary.save_directory('/Game',only_if_is_dirty=False,recursive=True)
