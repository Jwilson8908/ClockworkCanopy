#include "CanopyWidgetAuthoring.h"
#include "Modules/ModuleManager.h"
#include "WidgetBlueprint.h"
#include "WidgetBlueprintFactory.h"
#include "Blueprint/WidgetTree.h"
#include "Blueprint/UserWidget.h"
#include "Components/CanvasPanel.h"
#include "Components/CanvasPanelSlot.h"
#include "Components/TextBlock.h"
#include "Components/Button.h"
#include "Components/Border.h"
#include "Kismet2/BlueprintEditorUtils.h"
#include "Kismet2/KismetEditorUtilities.h"
#include "K2Node_ComponentBoundEvent.h"
#include "UObject/SavePackage.h"
#include "Misc/PackageName.h"
IMPLEMENT_MODULE(FDefaultModuleImpl,CanopyWidgetTools)
UBlueprint* UCanopyWidgetAuthoring::MakeResultWidget(const FString& PackagePath,const FString& Heading,const FString& Description){
 UPackage* P=CreatePackage(*PackagePath);
 auto* Factory=NewObject<UWidgetBlueprintFactory>(); Factory->ParentClass=UUserWidget::StaticClass();
 auto* B=Cast<UWidgetBlueprint>(Factory->FactoryCreateNew(UWidgetBlueprint::StaticClass(),P,*FPackageName::GetLongPackageAssetName(PackagePath),RF_Public|RF_Standalone,nullptr,GWarn));
 auto* T=B->WidgetTree.Get(); auto* Root=T->ConstructWidget<UCanvasPanel>(UCanvasPanel::StaticClass(),TEXT("ResultCanvas")); T->RootWidget=Root;
 auto Place=[&](UWidget* W,float X,float Y,float Width,float Height){auto* S=Root->AddChildToCanvas(W);S->SetAnchors(FAnchors(.5f,.5f));S->SetAlignment(FVector2D(.5f,.5f));S->SetPosition(FVector2D(X,Y));S->SetSize(FVector2D(Width,Height));};
 auto* BG=T->ConstructWidget<UBorder>();BG->SetBrushColor(FLinearColor(.018f,.028f,.03f,.97f));auto* BS=Root->AddChildToCanvas(BG);BS->SetAnchors(FAnchors(0,0,1,1));BS->SetOffsets(FMargin(0));
 auto Text=[&](FName Name,const FString& Value,float Y,int32 Size,FLinearColor Color){auto* W=T->ConstructWidget<UTextBlock>(UTextBlock::StaticClass(),Name);W->bIsVariable=true;W->SetText(FText::FromString(Value));auto F=W->GetFont();F.Size=Size;W->SetFont(F);W->SetColorAndOpacity(FSlateColor(Color));W->SetJustification(ETextJustify::Center);W->SetAutoWrapText(true);Place(W,0,Y,850,110);};
 Text(TEXT("GameTitle"),TEXT("CLOCKWORK CANOPY"),-240,22,FLinearColor(.7f,.48f,.18f));
 Text(TEXT("ResultTitle"),Heading,-120,48,FLinearColor(.95f,.67f,.27f));
 Text(TEXT("ResultDescription"),Description,0,24,FLinearColor(.85f,.9f,.88f));
 const bool Paused=Heading==TEXT("PAUSED");for(int I=0;I<(Paused?3:2);I++){FName N=Paused?(I==0?TEXT("ResumeButton"):(I==1?TEXT("RestartButton"):TEXT("QuitButton"))):(I?TEXT("QuitButton"):TEXT("RestartButton"));auto* Button=T->ConstructWidget<UButton>(UButton::StaticClass(),N);Button->bIsVariable=true;Button->SetBackgroundColor(FLinearColor(.5f,.32f,.1f));auto* L=T->ConstructWidget<UTextBlock>();L->SetText(FText::FromString(Paused?(I==0?TEXT("RESUME"):(I==1?TEXT("RESTART"):TEXT("QUIT"))):(I?TEXT("QUIT"):TEXT("RESTART"))));auto F=L->GetFont();F.Size=24;L->SetFont(F);L->SetColorAndOpacity(FSlateColor(FLinearColor::Black));Button->AddChild(L);Place(Button,Paused?(I-1)*290:(I?160:-160),155,270,70);}
 FBlueprintEditorUtils::MarkBlueprintAsStructurallyModified(B);FKismetEditorUtilities::CompileBlueprint(B);return B;
}
UEdGraphNode* UCanopyWidgetAuthoring::AddButtonClick(UBlueprint* B,FName Name){
 auto* Property=FindFProperty<FObjectProperty>(B->SkeletonGeneratedClass,Name);check(Property);
 auto* Delegate=FindFProperty<FMulticastDelegateProperty>(UButton::StaticClass(),TEXT("OnClicked"));
 auto* Graph=FBlueprintEditorUtils::FindEventGraph(B);auto* Node=NewObject<UK2Node_ComponentBoundEvent>(Graph);Graph->AddNode(Node,true,false);Node->CreateNewGuid();Node->InitializeComponentBoundEventParams(Property,Delegate);Node->AllocateDefaultPins();FBlueprintEditorUtils::MarkBlueprintAsStructurallyModified(B);return Node;
}

#include "K2Node_CallFunction.h"
UEdGraphNode* UCanopyWidgetAuthoring::AddFunctionCall(UEdGraph* Graph,const FString& Path){
 auto* F=LoadObject<UFunction>(nullptr,*Path);if(!Graph||!F)return nullptr;
 auto* N=NewObject<UK2Node_CallFunction>(Graph);Graph->AddNode(N,true,false);N->CreateNewGuid();N->SetFromFunction(F);N->AllocateDefaultPins();return N;
}

#include "Animation/WidgetAnimation.h"
#include "MovieScene.h"
#include "Tracks/MovieSceneFloatTrack.h"
#include "Sections/MovieSceneFloatSection.h"
UBlueprint* UCanopyWidgetAuthoring::MakeMainMenu(const FString& PackagePath,const FString& Instructor){
 auto* P=CreatePackage(*PackagePath);auto* Factory=NewObject<UWidgetBlueprintFactory>();Factory->ParentClass=UUserWidget::StaticClass();
 auto* B=Cast<UWidgetBlueprint>(Factory->FactoryCreateNew(UWidgetBlueprint::StaticClass(),P,*FPackageName::GetLongPackageAssetName(PackagePath),RF_Public|RF_Standalone,nullptr,GWarn));
 auto* T=B->WidgetTree.Get();auto* Root=T->ConstructWidget<UCanvasPanel>(UCanvasPanel::StaticClass(),TEXT("RootCanvas"));T->RootWidget=Root;
 auto Place=[](UCanvasPanel* Parent,UWidget* W,float X,float Y,float Width,float Height){auto* S=Parent->AddChildToCanvas(W);S->SetAnchors(FAnchors(.5f,.5f));S->SetAlignment(FVector2D(.5f,.5f));S->SetPosition(FVector2D(X,Y));S->SetSize(FVector2D(Width,Height));};
 auto* BG=T->ConstructWidget<UBorder>();BG->SetBrushColor(FLinearColor(.018f,.028f,.03f,1));auto* BS=Root->AddChildToCanvas(BG);BS->SetAnchors(FAnchors(0,0,1,1));BS->SetOffsets(FMargin(0));
 auto* Menu=T->ConstructWidget<UCanvasPanel>(UCanvasPanel::StaticClass(),TEXT("MenuPanel"));Menu->bIsVariable=true;Place(Root,Menu,0,0,1120,660);
 auto Text=[&](UCanvasPanel* Parent,FName Name,const FString& Value,float X,float Y,float W,float H,int32 Size,FLinearColor Color,bool Variable=false){auto* L=T->ConstructWidget<UTextBlock>(UTextBlock::StaticClass(),Name);L->bIsVariable=Variable;L->SetText(FText::FromString(Value));auto F=L->GetFont();F.Size=Size;L->SetFont(F);L->SetColorAndOpacity(FSlateColor(Color));L->SetAutoWrapText(true);Place(Parent,L,X,Y,W,H);return L;};
 Text(Menu,TEXT("Title"),TEXT("CLOCKWORK CANOPY"),0,-260,1000,85,48,FLinearColor(.95f,.67f,.27f));
 Text(Menu,TEXT("Subtitle"),TEXT("STEAM POWERED WORKSHOP"),0,-180,1000,45,19,FLinearColor(.7f,.75f,.73f));
 const TCHAR* Names[]={TEXT("PlayButton"),TEXT("ControlsButton"),TEXT("CreditsButton"),TEXT("QuitButton")};
 const TCHAR* Labels[]={TEXT("PLAY"),TEXT("CONTROLS"),TEXT("CREDITS"),TEXT("QUIT")};
 for(int I=0;I<4;I++){auto* Button=T->ConstructWidget<UButton>(UButton::StaticClass(),Names[I]);Button->bIsVariable=true;Button->SetBackgroundColor(FLinearColor(.55f,.36f,.12f));auto* L=T->ConstructWidget<UTextBlock>();L->SetText(FText::FromString(Labels[I]));auto F=L->GetFont();F.Size=24;L->SetFont(F);L->SetColorAndOpacity(FSlateColor(FLinearColor::Black));Button->AddChild(L);Place(Menu,Button,-330,-65+I*95,300,70);}
 auto* Info=T->ConstructWidget<UCanvasPanel>(UCanvasPanel::StaticClass(),TEXT("InfoPanel"));Info->bIsVariable=true;Place(Menu,Info,220,70,590,410);
 auto* Panel=T->ConstructWidget<UBorder>();Panel->SetBrushColor(FLinearColor(.055f,.078f,.08f,1));auto* Slot=Info->AddChildToCanvas(Panel);Slot->SetAnchors(FAnchors(0,0,1,1));Slot->SetOffsets(FMargin(0));
 Text(Info,TEXT("InfoTitle"),TEXT("THE WORKSHOP AWAITS"),0,-135,530,55,27,FLinearColor(.95f,.67f,.27f),true);
 Text(Info,TEXT("InfoBody"),TEXT("Recover the boiler cells and restore steam power.\n\nChoose Controls to learn the rules, or Play to enter the workshop."),0,40,530,260,23,FLinearColor(.87f,.92f,.9f),true);
 Text(Menu,TEXT("Footer"),TEXT("Jordan Wilson  |  GAM 303"),0,305,1000,35,16,FLinearColor(.6f,.68f,.67f));
 // Two genuine UMG timeline assets remain editable in the Animations panel.
 auto Fade=[&](FName Name,UWidget* Target,int Frames){auto* A=NewObject<UWidgetAnimation>(B,Name,RF_Transactional);auto* Scene=NewObject<UMovieScene>(A,Name,RF_Transactional);A->MovieScene=Scene;Scene->SetTickResolutionDirectly(FFrameRate(60,1));Scene->SetDisplayRate(FFrameRate(60,1));Scene->SetPlaybackRange(0,Frames);FGuid Id=Scene->AddPossessable(Target->GetName(),Target->GetClass());FWidgetAnimationBinding Binding;Binding.WidgetName=Target->GetFName();Binding.AnimationGuid=Id;A->AnimationBindings.Add(Binding);auto* Track=Scene->AddTrack<UMovieSceneFloatTrack>(Id);Track->SetPropertyNameAndPath(TEXT("RenderOpacity"),TEXT("RenderOpacity"));auto* Section=Cast<UMovieSceneFloatSection>(Track->CreateNewSection());Section->SetRange(TRange<FFrameNumber>(0,Frames+1));Section->GetChannel().AddCubicKey(FFrameNumber(0),0.f);Section->GetChannel().AddCubicKey(FFrameNumber(Frames),1.f);Track->AddSection(*Section);B->Animations.Add(A);};
 Fade(TEXT("MenuFadeIn"),Menu,42);Fade(TEXT("InfoFadeIn"),Info,24);
 FBlueprintEditorUtils::MarkBlueprintAsStructurallyModified(B);FKismetEditorUtilities::CompileBlueprint(B);return B;
}

void UCanopyWidgetAuthoring::FinalizeMenu(UBlueprint* B){
 if(auto* W=Cast<UWidgetBlueprint>(B)){for(auto& A:W->Animations){if(A&&A->MovieScene)A->MovieScene->Rename(*A->GetName(),A);}}
 TArray<UEdGraph*> Graphs;B->GetAllGraphs(Graphs);for(auto* G:Graphs){for(auto& N:G->Nodes){if(N&&!N->NodeGuid.IsValid())N->CreateNewGuid();}}
 FBlueprintEditorUtils::MarkBlueprintAsStructurallyModified(B);FKismetEditorUtilities::CompileBlueprint(B);
}
