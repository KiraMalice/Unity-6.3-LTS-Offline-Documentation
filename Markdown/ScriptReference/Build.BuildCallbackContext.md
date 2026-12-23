---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.BuildCallbackContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.BuildCallbackContext.html"
source_sha256: 20c0384531436c77eb7cdde344e7357d69bb011439ce755fa7072c3dd9281816
---

# BuildCallbackContext

class in
UnityEditor.Build

## Declaration

```csharp

```

### Description

Get a BuildCallbackContext object from a [IPreprocessBuildWithContext.OnPreprocessBuild](Build.IPreprocessBuildWithContext.OnPreprocessBuild.md) or Build.IPreprocessBuildWithContext.OnPostprocessBuild callback.

### Properties

| Property | Description |
| --- | --- |
| [IsContentOnlyBuild](Build.BuildCallbackContext.IsContentOnlyBuild.md) | Returns true if the build is a content only build type like an AssetBundle build. |
| [IsPlayerBuild](Build.BuildCallbackContext.IsPlayerBuild.md) | Returns true if the build is a player build type. |
| [Report](Build.BuildCallbackContext.Report.md) | The build report associated with this build. |
