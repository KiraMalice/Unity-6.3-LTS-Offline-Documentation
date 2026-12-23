---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.html"
source_sha256: 74bd93f6e7328d8ffd38cee26a11610e5cb1325afd56fe6332f3debffc419ede
---

# PBXProject

class in
UnityEditor.iOS.Xcode

## Declaration

```csharp

```

### Description

Represents an Xcode project (pbxproj file).

```csharp
using System.Collections;
using System.Collections.Generic;
using System.IO;
using UnityEngine;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_PBXProject  
{
    [PostProcessBuild]
    public static void OnPostprocessBuild(BuildTarget buildTarget, string pathToBuiltProject)
    {
        // Stop processing if build target is not iOS
        if (buildTarget != BuildTarget.iOS)
            return;

        // Initialize PBXProject
        string projectPath = PBXProject.GetPBXProjectPath(pathToBuiltProject);
        PBXProject pbxProject = new PBXProject();
        pbxProject.ReadFromFile(projectPath);

        // Perform any modifications you want to the PBXProject

        // Get the target GUID
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();

        // Add a new build configuration and add a new property to it
        string configName = "exampleConfig";
        pbxProject.AddBuildConfig(configName);
        string configGuid = pbxProject.BuildConfigByName(mainTargetGuid, configName);
        pbxProject.AddBuildPropertyForConfig(configGuid, "exampleProperty", "exampleValue");

        // Add a new file to project and to build list
        string filePath = Path.Combine(Application.dataPath, "Resources/InputFile.txt");
        string fileGuid = pbxProject.AddFile(filePath, "Resources/InputFile.txt");
        pbxProject.AddFileToBuild(mainTargetGuid, fileGuid);

        // Add frameworks to the project
        pbxProject.AddFrameworkToProject(mainTargetGuid, "CoreBluetooth.framework", false);
        pbxProject.AddFrameworkToProject(mainTargetGuid, "MapKit.framework", true);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }

}
```

### Properties

| Property | Description |
| --- | --- |
| [unityPostprocessTargetPhonyBuildPhaseName](iOS.Xcode.PBXProject-unityPostprocessTargetPhonyBuildPhaseName.md) | The name of the placeholder build phase, which Unity adds to indicate a place to add post-processing actions. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PBXProject](iOS.Xcode.PBXProject-ctor.md) | Creates a new instance of PBXProject class. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddAssetTagForFile](iOS.Xcode.PBXProject.AddAssetTagForFile.md) | Adds an asset tag for the given file. |
| [AddAssetTagToDefaultInstall](iOS.Xcode.PBXProject.AddAssetTagToDefaultInstall.md) | Adds the asset tag to the list of tags to download during initial installation. |
| [AddBuildConfig](iOS.Xcode.PBXProject.AddBuildConfig.md) | Creates a new set of build configurations for all targets in the project. |
| [AddBuildProperty](iOS.Xcode.PBXProject.AddBuildProperty.md) | Adds a value to the build property list in all the build configurations for the specified target(s). |
| [AddBuildPropertyForConfig](iOS.Xcode.PBXProject.AddBuildPropertyForConfig.md) | Adds a value to build property list of the given build configuration(s). |
| [AddCapability](iOS.Xcode.PBXProject.AddCapability.md) | Adds a target capability to the Xcode project. |
| [AddCopyFilesBuildPhase](iOS.Xcode.PBXProject.AddCopyFilesBuildPhase.md) | Creates a new Copy Files build phase for a given target. |
| [AddCopyFilesBuildPhaseBeforeTargetPostprocess](iOS.Xcode.PBXProject.AddCopyFilesBuildPhaseBeforeTargetPostprocess.md) | Creates a new Copy Files build phase for a given target. |
| [AddFile](iOS.Xcode.PBXProject.AddFile.md) | Adds a new file reference to the list of known files. |
| [AddFileToBuild](iOS.Xcode.PBXProject.AddFileToBuild.md) | Configure a file to build for the given native target. |
| [AddFileToBuildSection](iOS.Xcode.PBXProject.AddFileToBuildSection.md) | Configures file for building for the given native target on specific build section. |
| [AddFileToBuildWithFlags](iOS.Xcode.PBXProject.AddFileToBuildWithFlags.md) | Configure a file for building for the given target with specific compiler flags. |
| [AddFolderReference](iOS.Xcode.PBXProject.AddFolderReference.md) | Adds a new folder reference to the list of known files. |
| [AddFrameworksBuildPhase](iOS.Xcode.PBXProject.AddFrameworksBuildPhase.md) | Creates a new frameworks build phase for given target. |
| [AddFrameworkToProject](iOS.Xcode.PBXProject.AddFrameworkToProject.md) | Adds a system framework dependency for the specified target. |
| [AddHeadersBuildPhase](iOS.Xcode.PBXProject.AddHeadersBuildPhase.md) | Creates a new headers build phase for a given target. |
| [AddKnownRegion](iOS.Xcode.PBXProject.AddKnownRegion.md) | Adds the provided regions to the Xcode Project. |
| [AddLocaleVariantFile](iOS.Xcode.PBXProject.AddLocaleVariantFile.md) | Adds Locale to Variant Group of Xcode Project for iOS platform. |
| [AddPublicHeaderToBuild](iOS.Xcode.PBXProject.AddPublicHeaderToBuild.md) | Configures a file for building for the given native target as a public header. |
| [AddRemotePackageFrameworkToProject](iOS.Xcode.PBXProject.AddRemotePackageFrameworkToProject.md) | Adds a remote package framework dependency for the specified target. |
| [AddRemotePackageReferenceAtBranch](iOS.Xcode.PBXProject.AddRemotePackageReferenceAtBranch.md) | Adds a reference to the remote package at the given branch. |
| [AddRemotePackageReferenceAtRevision](iOS.Xcode.PBXProject.AddRemotePackageReferenceAtRevision.md) | Adds a reference to the remote package at the given revision. |
| [AddRemotePackageReferenceAtVersion](iOS.Xcode.PBXProject.AddRemotePackageReferenceAtVersion.md) | Adds a reference to the remote package at the given version. |
| [AddRemotePackageReferenceAtVersionUpToNextMajor](iOS.Xcode.PBXProject.AddRemotePackageReferenceAtVersionUpToNextMajor.md) | Adds a reference to the remote package at the given version and allows updates up to the next major version. |
| [AddRemotePackageReferenceAtVersionUpToNextMinor](iOS.Xcode.PBXProject.AddRemotePackageReferenceAtVersionUpToNextMinor.md) | Adds a reference to the remote package at the given version and allows updates up to the next minor version. |
| [AddRemotePackageReferenceWithVersionRange](iOS.Xcode.PBXProject.AddRemotePackageReferenceWithVersionRange.md) | Adds a reference to the remote package and allows updates in the given version range. |
| [AddResourcesBuildPhase](iOS.Xcode.PBXProject.AddResourcesBuildPhase.md) | Creates a new resources build phase for a given target. |
| [AddShellScriptBuildPhase](iOS.Xcode.PBXProject.AddShellScriptBuildPhase.md) | Creates a new copy shell script phase for a given target. |
| [AddShellScriptBuildPhaseBeforeTargetPostprocess](iOS.Xcode.PBXProject.AddShellScriptBuildPhaseBeforeTargetPostprocess.md) | Creates a new copy shell script phase for a given target. |
| [AddSourcesBuildPhase](iOS.Xcode.PBXProject.AddSourcesBuildPhase.md) | Creates a new sources build phase for a given target. |
| [AddTarget](iOS.Xcode.PBXProject.AddTarget.md) | Creates a new native target. |
| [AddTargetDependency](iOS.Xcode.PBXProject.AddTargetDependency.md) | Creates a dependency between this target and another target. The other target may be in a different project. |
| [BuildConfigByName](iOS.Xcode.PBXProject.BuildConfigByName.md) | Returns the GUID of build configuration with the given name for the specific target. |
| [BuildConfigNames](iOS.Xcode.PBXProject.BuildConfigNames.md) | Returns the names of the build configurations available in the project. |
| [ClearKnownRegions](iOS.Xcode.PBXProject.ClearKnownRegions.md) | Removes the deprecated regions that get added automatically in Xcode Project. |
| [ContainsFileByProjectPath](iOS.Xcode.PBXProject.ContainsFileByProjectPath.md) | Checks if the project contains a file with the given project path. |
| [ContainsFileByRealPath](iOS.Xcode.PBXProject.ContainsFileByRealPath.md) | Checks if the project contains a file with the given physical path. |
| [ContainsFramework](iOS.Xcode.PBXProject.ContainsFramework.md) | Checks whether the given system framework is a dependency of a target. |
| [FindFileGuidByProjectPath](iOS.Xcode.PBXProject.FindFileGuidByProjectPath.md) | Finds a file with the given project path in the project. |
| [FindFileGuidByRealPath](iOS.Xcode.PBXProject.FindFileGuidByRealPath.md) | Finds a file with the given physical path in the project. |
| [GetAllBuildPhasesForTarget](iOS.Xcode.PBXProject.GetAllBuildPhasesForTarget.md) | Returns all build phases for the specified target. |
| [GetBaseReferenceForConfig](iOS.Xcode.PBXProject.GetBaseReferenceForConfig.md) | Gets the base configuration reference GUID for the specified build configuration. |
| [GetBuildPhaseName](iOS.Xcode.PBXProject.GetBuildPhaseName.md) | Returns the name of the build phase with the specified GUID. |
| [GetBuildPhaseType](iOS.Xcode.PBXProject.GetBuildPhaseType.md) | Returns the type of the build phase with the specified GUID. |
| [GetBuildPropertyForAnyConfig](iOS.Xcode.PBXProject.GetBuildPropertyForAnyConfig.md) | Gets a build property value for the given name in all the build configurations for the specified target(s). If a property has multiple values, those are delimited by a space. |
| [GetBuildPropertyForConfig](iOS.Xcode.PBXProject.GetBuildPropertyForConfig.md) | Gets a build property value for the given name in the specified build configuration(s). If a property has multiple values they are delimited by a space. |
| [GetCompileFlagsForFile](iOS.Xcode.PBXProject.GetCompileFlagsForFile.md) | Returns compile flags set for the specific file on a given target. |
| [GetCopyFilesBuildPhaseByTarget](iOS.Xcode.PBXProject.GetCopyFilesBuildPhaseByTarget.md) | Returns the GUID of matching copy files build phase for the given target. |
| [GetEntitlementFilePathForTarget](iOS.Xcode.PBXProject.GetEntitlementFilePathForTarget.md) | Returns the relative path to the entitlement file for the specified build target. |
| [GetFrameworksBuildPhaseByTarget](iOS.Xcode.PBXProject.GetFrameworksBuildPhaseByTarget.md) | Returns the GUID of frameworks build phase for the given target. |
| [GetHeadersBuildPhaseByTarget](iOS.Xcode.PBXProject.GetHeadersBuildPhaseByTarget.md) | Returns the GUID of the headers build phase for the given target. |
| [GetRealPathsOfAllFiles](iOS.Xcode.PBXProject.GetRealPathsOfAllFiles.md) | Return a list of all known files. |
| [GetResourcesBuildPhaseByTarget](iOS.Xcode.PBXProject.GetResourcesBuildPhaseByTarget.md) | Returns the GUID of resources build phase for the given target. |
| [GetShellScriptBuildPhaseForTarget](iOS.Xcode.PBXProject.GetShellScriptBuildPhaseForTarget.md) | Returns the GUID of matching copy shell script build phase for the given target. |
| [GetSourcesBuildPhaseByTarget](iOS.Xcode.PBXProject.GetSourcesBuildPhaseByTarget.md) | Returns the GUID of sources build phase for the given target. |
| [GetTargetProductFileRef](iOS.Xcode.PBXProject.GetTargetProductFileRef.md) | Returns the file reference of the artifact created by building target. |
| [GetUnityFrameworkTargetGuid](iOS.Xcode.PBXProject.GetUnityFrameworkTargetGuid.md) | Returns the GUID of the framework target in Unity project. |
| [GetUnityMainTargetGuid](iOS.Xcode.PBXProject.GetUnityMainTargetGuid.md) | Returns the GUID of the main target in Unity project. |
| [InsertCopyFilesBuildPhase](iOS.Xcode.PBXProject.InsertCopyFilesBuildPhase.md) | Creates a new copy files build phase for a given target. |
| [InsertShellScriptBuildPhase](iOS.Xcode.PBXProject.InsertShellScriptBuildPhase.md) | Creates a new shell script build phase for a given target. |
| [ProjectGuid](iOS.Xcode.PBXProject.ProjectGuid.md) | Returns the GUID of the project. |
| [ReadFromFile](iOS.Xcode.PBXProject.ReadFromFile.md) | Reads the project from a file identified by the given path. |
| [ReadFromStream](iOS.Xcode.PBXProject.ReadFromStream.md) | Reads the project from the given text reader. |
| [ReadFromString](iOS.Xcode.PBXProject.ReadFromString.md) | Reads the project from the given string. |
| [RemoveAssetTag](iOS.Xcode.PBXProject.RemoveAssetTag.md) | Removes an asset tag. |
| [RemoveAssetTagForFile](iOS.Xcode.PBXProject.RemoveAssetTagForFile.md) | Removes an asset tag for the given file. |
| [RemoveAssetTagFromDefaultInstall](iOS.Xcode.PBXProject.RemoveAssetTagFromDefaultInstall.md) | Removes the asset tag from the list of tags to download during initial installation. |
| [RemoveBuildConfig](iOS.Xcode.PBXProject.RemoveBuildConfig.md) | Removes all build configurations with the given name from all targets in the project. |
| [RemoveFile](iOS.Xcode.PBXProject.RemoveFile.md) | Removes the given file from project. |
| [RemoveFileFromBuild](iOS.Xcode.PBXProject.RemoveFileFromBuild.md) | Removes the given file from the list of files to build for the given target. |
| [RemoveFrameworkFromProject](iOS.Xcode.PBXProject.RemoveFrameworkFromProject.md) | Removes a system framework dependency for the specified target. |
| [ReplaceFile](iOS.Xcode.PBXProject.ReplaceFile.md) | Replaces a specified file with a new file. |
| [SetBaseReferenceForConfig](iOS.Xcode.PBXProject.SetBaseReferenceForConfig.md) | Sets the base configuration reference for the specified build configuration. |
| [SetBuildProperty](iOS.Xcode.PBXProject.SetBuildProperty.md) | Sets a build property to the given value in all build configurations for the specified target(s). |
| [SetBuildPropertyForConfig](iOS.Xcode.PBXProject.SetBuildPropertyForConfig.md) | Sets a build property to the given value in the specified build configuration(s). |
| [SetCompileFlagsForFile](iOS.Xcode.PBXProject.SetCompileFlagsForFile.md) | Sets the compilation flags for the given file in the given target. |
| [SetDevelopmentRegion](iOS.Xcode.PBXProject.SetDevelopmentRegion.md) | Sets the default language and region for the bundle in Xcode Project. |
| [SetTeamId](iOS.Xcode.PBXProject.SetTeamId.md) | Sets the Team ID of an Xcode project. |
| [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md) | Returns the GUID of the native target with the given name. |
| [UpdateBuildProperty](iOS.Xcode.PBXProject.UpdateBuildProperty.md) | Adds and removes values from a build property in all build configurations for the specified target(s). |
| [UpdateBuildPropertyForConfig](iOS.Xcode.PBXProject.UpdateBuildPropertyForConfig.md) | Adds and removes values from a build property in the given build configuration. |
| [WriteToFile](iOS.Xcode.PBXProject.WriteToFile.md) | Writes the project contents to the specified file. |
| [WriteToStream](iOS.Xcode.PBXProject.WriteToStream.md) | Writes the project contents to the specified text writer. |
| [WriteToString](iOS.Xcode.PBXProject.WriteToString.md) | Writes the contents of the project to string. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetPBXProjectPath](iOS.Xcode.PBXProject.GetPBXProjectPath.md) | Returns the path to PBX project in the given Unity build path. |
| [GetUnityTestTargetName](iOS.Xcode.PBXProject.GetUnityTestTargetName.md) | Returns the default test target name. |
| [IsBuildable](iOS.Xcode.PBXProject.IsBuildable.md) | Checks if a file with the given extension can be built by Xcode. |
| [IsKnownExtension](iOS.Xcode.PBXProject.IsKnownExtension.md) | Checks if files with the given extension are known to PBXProject. |
