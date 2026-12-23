---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.StageHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.StageHandle.html"
source_sha256: 9975c420f10f9da715d3e49ec585eda97af0e47a62ad4edd1c351b84e36846b4
---

# StageHandle

struct in
UnityEditor.SceneManagement

## Declaration

```csharp

```

### Description

Struct that represents a stage handle.

A stage is an editing context which includes a collection of Scenes. The main stage contains all the currently open regular Scenes, while a Prefab stage contains a preview Scene used solely for editing the Prefab in.  
  
The breadcrumbs which are shown in the Scene view when in Prefab Mode each represent a stage.

### Public Methods

| Method | Description |
| --- | --- |
| [Contains](SceneManagement.StageHandle.Contains.md) | Does the stage contain the given GameObject? |
| [FindComponentOfType](SceneManagement.StageHandle.FindComponentOfType.md) | Returns the first active loaded object of the given type. |
| [FindComponentsOfType](SceneManagement.StageHandle.FindComponentsOfType.md) | Returns a list of all active loaded objects of the given type. |
| [IsValid](SceneManagement.StageHandle.IsValid.md) | Is this stage handle valid? |
