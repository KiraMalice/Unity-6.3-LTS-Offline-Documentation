---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.GameManagerDependencyInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.GameManagerDependencyInfo.html"
source_sha256: b7ed3833e0a88ab889e2d010d0ab305b0da2a161fafc247055bd02ab01a58136
---

# GameManagerDependencyInfo

struct in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Contains dependency information for internal Unity game manager classes. Call [ContentBuildInterface.WriteGameManagersSerializedFile](Build.Content.ContentBuildInterface.WriteGameManagersSerializedFile.md) or ContentBuildInterface.CalculatePlayerDependenciesForGameManagers to get an instance of this class.

Note: this class and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [includedTypes](Build.Content.GameManagerDependencyInfo-includedTypes.md) | The project-wide identifiers for the game manager classes referenced in this collection of dependency information. |
| [managerObjects](Build.Content.GameManagerDependencyInfo-managerObjects.md) | The project-wide identifiers for the game manager classes referenced in this collection of dependency information. |
| [referencedObjects](Build.Content.GameManagerDependencyInfo-referencedObjects.md) | The project-wide identifiers for any objects referenced by the manager classes in the managerObjects list. |
