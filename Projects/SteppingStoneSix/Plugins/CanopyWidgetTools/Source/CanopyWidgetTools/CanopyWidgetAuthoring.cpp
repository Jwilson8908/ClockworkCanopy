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
 auto Text=[&](FName Name,const FString& Value,float Y,int32 Size,FLinearColor Color){auto* W=T->ConstructWidget<UTextBlock>(UTextBlock::StaticClass(),Name);W->SetText(FText::FromString(Value));auto F=W->GetFont();F.Size=Size;W->SetFont(F);W->SetColorAndOpacity(FSlateColor(Color));W->SetJustification(ETextJustify::Center);W->SetAutoWrapText(true);Place(W,0,Y,850,110);};
 Text(TEXT("GameTitle"),TEXT("CLOCKWORK CANOPY"),-240,22,FLinearColor(.7f,.48f,.18f));
 Text(TEXT("ResultTitle"),Heading,-120,48,FLinearColor(.95f,.67f,.27f));
 Text(TEXT("ResultDescription"),Description,0,24,FLinearColor(.85f,.9f,.88f));
 for(int I=0;I<2;I++){FName N=I?TEXT("QuitButton"):TEXT("RestartButton");auto* Button=T->ConstructWidget<UButton>(UButton::StaticClass(),N);Button->bIsVariable=true;Button->SetBackgroundColor(FLinearColor(.5f,.32f,.1f));auto* L=T->ConstructWidget<UTextBlock>();L->SetText(FText::FromString(I?TEXT("QUIT"):TEXT("RESTART")));auto F=L->GetFont();F.Size=24;L->SetFont(F);L->SetColorAndOpacity(FSlateColor(FLinearColor::Black));Button->AddChild(L);Place(Button,I?160:-160,155,270,70);}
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
