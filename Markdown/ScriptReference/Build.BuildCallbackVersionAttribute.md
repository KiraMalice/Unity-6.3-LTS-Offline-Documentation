---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.BuildCallbackVersionAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.BuildCallbackVersionAttribute.html"
source_sha256: 82e7b96398eaa9f4aacfc9758a5d68db92b3ff28dc6334a094d0296310642116
---

# BuildCallbackVersionAttribute

class in
UnityEditor.Build

## Declaration

```csharp

```

### Description

Attribute to provide a version number for IProcessSceneWithReport callbacks.

This attribute is used to inform the build system when the callback implementation changes and the build result needs to be regenerated. Therefore, developers should bump the version number when changing the implementation of the callback. If the attribute is not specified, the implied version number is 1.  
  
 Additional resources: [IProcessSceneWithReport](Build.IProcessSceneWithReport.md), EditorBuildSettings.UseParallelAssetBundleBuilding

### Properties

| Property | Description |
| --- | --- |
| [Version](Build.BuildCallbackVersionAttribute.Version.md) | Version number. |

### Constructors

| Constructor | Description |
| --- | --- |
| [BuildCallbackVersionAttribute](Build.BuildCallbackVersionAttribute-ctor.md) | Constructor taking the version number for the callback. |
