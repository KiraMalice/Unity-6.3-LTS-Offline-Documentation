---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Resource.BindVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Resource.BindVariant.html"
source_sha256: 6d641a3765734e85184ed2b993007121c5e36b6b52c190815c5c88e8ddd85d2a
---

# [Resource](iOS.Resource.md).BindVariant

## Declaration

```csharp
public iOS.Resource BindVariant(string path,
iOSDeviceRequirement requirement);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path to the source file for this variant. |
| requirement | Device requirements that select this variant at download time. |

### Returns

**Resource**
The resulting [Resource](iOS.Resource.md) instance after the operation.

### Description

Adds a file variant selected by device requirements and returns the same instance for method chaining.

Use this overload to select a variant based on hardware capabilities such as memory or graphics tier. Call this method multiple times to register variants for different device profiles. This method throws an exception if called on a resource created with a source file path.

---

## Declaration

```csharp
public iOS.Resource BindVariant(string path,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path to the source file for this variant. |
| name | Variant name matching a file extension configured in **Player Settings** > **iOS** > **On Demand Resources**. |

### Returns

**Resource**
The resulting [Resource](iOS.Resource.md) instance after the operation.

### Description

Adds a file variant selected by named extension and returns the same instance for method chaining.

Use this overload to select a variant by a named file extension whose device requirements you configure separately in **Player Settings** > **iOS** > **On Demand Resources**. Call this method multiple times to register variants for different configurations. This method throws an exception if called on a resource created with a source file path.
