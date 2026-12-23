---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.PrefabOverride.Apply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.PrefabOverride.Apply.html"
source_sha256: 6b757059a88173d3d71f28faa710c4a0d853b2203fbd92174337ff080ce627c9
---

# [PrefabOverride](SceneManagement.PrefabOverride.md).Apply

## Declaration

```csharp
public void Apply(string prefabAssetPath);
```

## Declaration

```csharp
public void Apply();
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefabAssetPath | The path of the Prefab Asset to apply to. |

### Description

Applies the override to the Prefab Asset at the given path.

If no asset path is provided, the override is applied to the outermost Prefab available.
