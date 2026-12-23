---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.ChainGeometry-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.ChainGeometry-ctor.html"
source_sha256: fa9ea25e40efe8564fe36997565244d189e1a5947e75212ceac0cc5d32346052
---

# ChainGeometry Constructor

## Declaration

```csharp
public ChainGeometry(NativeArray<Vector2> vertices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices that will create the ChainSegment shapes. |

### Description

Create the geometry of a Chain using the specified vertices.

---

## Declaration

```csharp
public ChainGeometry(ReadOnlySpan<Vector2> vertices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices that will create the ChainSegment shapes. |

### Description

Create the geometry of a chain using the specified vertices.
