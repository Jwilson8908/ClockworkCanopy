from graph_helpers import *
from pathlib import Path
import json
root=Path(__file__).resolve().parent
S=u.get_engine_subsystem(u.SubobjectDataSubsystem);F=u.SubobjectDataBlueprintFunctionLibrary

def bp(path,parent=u.Actor):return asset(path) if u.EditorAssetLibrary.does_asset_exist(path) else B.create_blueprint_asset_with_parent(path,parent)
def comp(bp,typ,name,parent=None,root=False):
 hs=S.k2_gather_subobject_data_for_blueprint(bp)
 for h in hs:
  d=F.get_data(h)
  if str(F.get_variable_name(d))==name:return h,F.get_object_for_blueprint(d,bp)
 h,why=S.add_new_subobject(u.AddNewSubobjectParams(parent_handle=parent or hs[0],new_class=typ,blueprint_context=bp));assert F.is_handle_valid(h),str(why)
 S.rename_subobject(h,name)
 if root:S.make_new_scene_root(hs[0],h,bp)
 return h,F.get_object(F.get_data(h))
def variable(bp,name,typ,default):
 e=eventgraph(bp)
 if name not in [str(x) for x in B.list_member_variable_names(bp)]:assert e.add_member_variable(name,B.get_basic_type_by_name(typ),default)
def clear(e):
 e.remove_nodes([n for n in e.list_all_nodes() if n.get_class().get_name()!='K2Node_FunctionEntry'])
 for n in e.list_comment_nodes():e.remove_comment_node(n)
def fn(bp,name,args=[]):
 e=func(bp,name);clear(e)
 for n,t in args:
  if not e.find_graph_entry_pin().get_owning_node().find_output_pin(n).is_valid():e.add_graph_input_parameter(n,t)
 return e
def edata(e,name,n,p):wire(e.find_graph_entry_pin().get_owning_node(),name,n,p)
def selfn(e,x,y):return pos(e.create_node_from_name('Variables|Getareferencetoself',u.Vector2D(x,y),[]),x,y)
def cast(e,bp,x,y):
 n=pos(e.create_node_from_name('Utilities|Casting|CastToCharacter',u.Vector2D(x,y),[]),x,y);assert e.retarget_node_class(n,u.Character,cls(bp));return n
def cr(n,t,p):assert [p_ for p_ in n.list_output_pins() if str(p_.get_pin_name()).startswith('As')][0].try_create_connection(pin(t,p))
def timer(e,name,seconds,x,y,loop=True):
 n=call(e,'/Script/Engine.KismetSystemLibrary.K2_SetTimer',x,y);val(n,'FunctionName',name);val(n,'Time',seconds);val(n,'bLooping',str(loop).lower());sn=selfn(e,x,y+210);wire(sn,'self',n,'Object');return n
def location(e,name,x,y):
 g=get(e,name,x,y);l=call(e,'/Script/Engine.SceneComponent.K2_GetComponentLocation',x+220,y);data(g,l,'self');return l
def mesh(bp,name,shape,loc,scale,parent=None,root=False,material='M_Brass'):
 h,c=comp(bp,u.StaticMeshComponent,name,parent,root);c.set_static_mesh(asset('/Engine/BasicShapes/'+shape));c.set_editor_property('relative_location',u.Vector(*loc));c.set_editor_property('relative_scale3d',u.Vector(*scale));c.set_collision_profile_name('BlockAllDynamic')
 m=asset('/Game/Materials/'+material)
 if m:c.set_material(0,m)
 return h,c
