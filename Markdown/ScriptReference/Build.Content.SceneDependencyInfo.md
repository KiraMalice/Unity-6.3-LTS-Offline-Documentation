---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.SceneDependencyInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.SceneDependencyInfo.html"
source_sha256: 333d4daa89e21585d5f52c22c06e5f4b665cdb70f873ae9974b585a3eca77ef6
---

# SceneDependencyInfo

struct in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Scene dependency information generated from the [ContentBuildInterface.CalculatePlayerDependenciesForScene](Build.Content.ContentBuildInterface.CalculatePlayerDependenciesForScene.md) API.

Note: this class and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [globalUsage](Build.Content.SceneDependencyInfo-globalUsage.md) | Lighting information used by the Scene. |
| [includedTypes](Build.Content.SceneDependencyInfo-includedTypes.md) | Types that are used by scene objects. |
| [referencedObjects](Build.Content.SceneDependencyInfo-referencedObjects.md) | List of objects referenced by the Scene. |
| [scene](Build.Content.SceneDependencyInfo-scene.md) | Scene's original asset path. |
