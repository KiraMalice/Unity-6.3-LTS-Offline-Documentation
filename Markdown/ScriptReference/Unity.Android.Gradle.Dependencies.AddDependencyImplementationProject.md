---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Dependencies.AddDependencyImplementationProject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Dependencies.AddDependencyImplementationProject.html"
source_sha256: 55369ffac219de846d23a9e63e1790613514994d631d6a5771310359c4d79674
---

# [Dependencies](Unity.Android.Gradle.Dependencies.md).AddDependencyImplementationProject

## Declaration

```csharp
public Unity.Android.Gradle.Element AddDependencyImplementationProject(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Project name. |

### Returns

**Element**
The added dependency.

### Description

Adds a plugin implementation element with project: "implementation project(':{name}')".
