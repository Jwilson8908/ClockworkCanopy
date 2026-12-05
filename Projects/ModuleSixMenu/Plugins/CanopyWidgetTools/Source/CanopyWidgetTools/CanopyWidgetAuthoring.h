#pragma once
#include "Kismet/BlueprintFunctionLibrary.h"
#include "CanopyWidgetAuthoring.generated.h"
UCLASS()
class CANOPYWIDGETTOOLS_API UCanopyWidgetAuthoring : public UBlueprintFunctionLibrary {
 GENERATED_BODY()
public:
 UFUNCTION(BlueprintCallable, Category="Canopy Authoring") static void FinalizeMenu(UBlueprint* Blueprint);
 UFUNCTION(BlueprintCallable, Category="Canopy Authoring") static UBlueprint* MakeMainMenu(const FString& PackagePath,const FString& Instructor);
 UFUNCTION(BlueprintCallable, Category="Canopy Authoring") static UBlueprint* MakeResultWidget(const FString& PackagePath,const FString& Heading,const FString& Description);
 UFUNCTION(BlueprintCallable, Category="Canopy Authoring") static UEdGraphNode* AddFunctionCall(UEdGraph* Graph,const FString& FunctionPath);
 UFUNCTION(BlueprintCallable, Category="Canopy Authoring") static UEdGraphNode* AddButtonClick(UBlueprint* Blueprint,FName ButtonName);
};
