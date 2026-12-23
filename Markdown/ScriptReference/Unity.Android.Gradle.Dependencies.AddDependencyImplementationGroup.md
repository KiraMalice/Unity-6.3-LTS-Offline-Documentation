---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Dependencies.AddDependencyImplementationGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Dependencies.AddDependencyImplementationGroup.html"
source_sha256: 976fb8ffa597cef6114c0d9023f8797fed28b686669eff977c21d3d3a7611ce2
---

# [Dependencies](Unity.Android.Gradle.Dependencies.md).AddDependencyImplementationGroup

## Declaration

```csharp
public Unity.Android.Gradle.Element AddDependencyImplementationGroup(string nameSpace,
string name,
string version);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameSpace | Library dependency namespace. |
| name | Library dependency name. |
| version | Library dependency version. |

### Returns

**Element**
The added dependency.

### Description

Adds a plugin implementation element as group: "implementation group: '{namespace}', name: '{name}', version: '{version}'".
