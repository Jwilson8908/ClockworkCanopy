using UnrealBuildTool;
public class CanopyWidgetTools : ModuleRules { public CanopyWidgetTools(ReadOnlyTargetRules Target):base(Target) { PCHUsage=PCHUsageMode.UseExplicitOrSharedPCHs; PublicDependencyModuleNames.AddRange(new[]{"Core","CoreUObject","Engine","UMG","UnrealEd","UMGEditor","BlueprintGraph","KismetCompiler","Kismet","SlateCore","MovieScene","MovieSceneTracks"}); } }
