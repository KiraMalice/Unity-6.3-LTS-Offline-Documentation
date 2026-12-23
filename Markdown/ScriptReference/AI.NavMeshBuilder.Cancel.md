---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuilder.Cancel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuilder.Cancel.html"
source_sha256: c5a2fedb5d73aef9bdd87dc4acdbc2d7ac1c795b3716374e90f965653ed4e816
---

# [NavMeshBuilder](AI.NavMeshBuilder.md).Cancel

## Declaration

```csharp
public static void Cancel(AI.NavMeshData data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | The data associated with asynchronous updating. |

### Description

Cancels an asynchronous update of the specified NavMesh data.

Additional resources: [NavMeshBuilder.UpdateNavMeshDataAsync](AI.NavMeshBuilder.UpdateNavMeshDataAsync.md).

---

## Declaration

```csharp
Obsolete 


public static void Cancel();
```

### Description

Cancel NavMesh construction.

Available only at edit time.  
  
Additional resources: NavMeshBuilder.BuildNavMeshAsync
