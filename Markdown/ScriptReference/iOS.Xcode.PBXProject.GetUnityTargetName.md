---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject.GetUnityTargetName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject.GetUnityTargetName.html"
source_sha256: e16bd8e2261a85ce597759f57dd5be66b8d0bedf33464cfeebfa2365b6ad68c9
---

**Removed**

# [PBXProject](iOS.Xcode.PBXProject.md).GetUnityTargetName

## Declaration

```csharp
Obsolete 


public static string GetUnityTargetName();
```

### Returns

**string**
The default main target name.

### Description

Deprecated. Returns the default main target name in Unity project.

Deprecated. The returned target name can then be used to retrieve the GUID of the target via [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md) function. This function can only be used in Unity-generated projects. Use [GetUnityMainTargetGuid](iOS.Xcode.PBXProject.GetUnityMainTargetGuid.md) or [GetUnityFrameworkTargetGuid](iOS.Xcode.PBXProject.GetUnityFrameworkTargetGuid.md) to get GUID. You need not call [TargetGuidByName](iOS.Xcode.PBXProject.TargetGuidByName.md) function.
