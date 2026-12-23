---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Dependencies.AddDependencyImplementationFileTree.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Dependencies.AddDependencyImplementationFileTree.html"
source_sha256: ae505a469ab2d987cf465b4d9cc66e13326f4045fd2ad80ddc660ee61d1096ec
---

# [Dependencies](Unity.Android.Gradle.Dependencies.md).AddDependencyImplementationFileTree

## Declaration

```csharp
public Unity.Android.Gradle.Element AddDependencyImplementationFileTree(string dir,
string[] includeFilter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dir | Files to search directory. |
| includeFilter | Array of filters. |

### Returns

**Element**
The added dependency.

### Description

Adds a plugin implementation element with fileTree: "implementation fileTree(':{name}')".
