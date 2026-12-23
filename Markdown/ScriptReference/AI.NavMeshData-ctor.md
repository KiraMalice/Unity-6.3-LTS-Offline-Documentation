---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshData-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshData-ctor.html"
source_sha256: 2dafb129b3e25c1ca9427647a50481c85bc69a727cf94d299850b16e3d46b42c
---

# NavMeshData Constructor

## Declaration

```csharp
public NavMeshData();
```

### Description

Constructs a new object for representing a NavMesh for the default agent type.

At construction this NavMesh is empty, i.e. there are no polygons. You can use this class to create, build and add a NavMesh at runtime.

---

## Declaration

```csharp
public NavMeshData(int agentTypeID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| agentTypeID | The agent type ID to create a NavMesh for. |

### Description

Constructs a new object representing a NavMesh for the specified agent type.
