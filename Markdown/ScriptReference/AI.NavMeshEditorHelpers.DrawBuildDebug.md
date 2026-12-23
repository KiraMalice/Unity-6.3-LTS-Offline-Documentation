---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshEditorHelpers.DrawBuildDebug.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshEditorHelpers.DrawBuildDebug.html"
source_sha256: 1a08f88e27a9a2e5b9ae77d4e496c69d192fe90912f0fec31fa1ab076b06e1bd
---

# [NavMeshEditorHelpers](AI.NavMeshEditorHelpers.md).DrawBuildDebug

## Declaration

```csharp
public static void DrawBuildDebug(AI.NavMeshData navMeshData,
AI.NavMeshBuildDebugFlags flags = NavMeshBuildDebugFlags.All);
```

### Parameters

| Parameter | Description |
| --- | --- |
| navMeshData | NavMesh object for which debug data has been deliberately collected during the build process. |
| flags | Bitmask that designates the types of data to show at one time. |

### Description

Displays in the Editor the precise intermediate data used during the build process of the specified NavMesh.

Additional resources: [NavMeshBuildSettings.debug](AI.NavMeshBuildSettings-debug.md).

```csharp
using System.Collections.Generic;
using UnityEditor.AI;
using UnityEngine;
using UnityEngine.AI;

public class NavMeshBuildDebugDraw : MonoBehaviour
{
    NavMeshData m_NavMeshData;

    void Start()
    {
        var bounds = new Bounds(transform.position, new Vector3(100.0f, 100.0f, 100.0f));
        var markups = new List<NavMeshBuildMarkup>();
        var sources = new List<NavMeshBuildSource>();
        NavMeshEditorHelpers.CollectSourcesInStage(
            bounds, ~0, NavMeshCollectGeometry.RenderMeshes, 0, markups, gameObject.scene, sources);

        var settings = NavMesh.GetSettingsByID(0);
        var debug = new NavMeshBuildDebugSettings();
        debug.flags = NavMeshBuildDebugFlags.All;
        settings.debug = debug;

        m_NavMeshData = new NavMeshData();
        UnityEngine.AI.NavMeshBuilder.UpdateNavMeshDataAsync(m_NavMeshData, settings, sources, bounds);
    }

    void OnDrawGizmos()
    {
        NavMeshEditorHelpers.DrawBuildDebug(
            m_NavMeshData, NavMeshBuildDebugFlags.Regions | NavMeshBuildDebugFlags.SimplifiedContours);
    }
}
```
