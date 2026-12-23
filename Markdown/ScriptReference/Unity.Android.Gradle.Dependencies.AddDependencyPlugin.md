---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Dependencies.AddDependencyPlugin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Dependencies.AddDependencyPlugin.html"
source_sha256: 787ef755a5a8c4dd46c01560bd0448cbdfde3caec59a3f17e087464b705840d1
---

# [Dependencies](Unity.Android.Gradle.Dependencies.md).AddDependencyPlugin

## Declaration

```csharp
public Unity.Android.Gradle.GradlePlugin AddDependencyPlugin(string name,
string version,
bool apply);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Plugin name. |
| version | Plugin version. |
| apply | Should plugin be applied. |

### Returns

**GradlePlugin**
The added dependency.

### Description

Adds a plugin as a dependency.
