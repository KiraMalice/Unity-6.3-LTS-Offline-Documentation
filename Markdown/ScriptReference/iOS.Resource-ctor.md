---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Resource-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Resource-ctor.html"
source_sha256: 322062d6d1c6f0af0eab5b2310aad566718f2e9d0c2b913fcd29b29272d526ca
---

# Resource Constructor

## Declaration

```csharp
public Resource(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Asset catalog entry name for this resource. |

### Description

Creates a file resource with the specified name, without a source file path.

Use this constructor when you intend to supply device-specific files using [Resource.BindVariant](iOS.Resource.BindVariant.md). Don't use this constructor if the resource has a single source file; use the two-parameter constructor instead.

---

## Declaration

```csharp
public Resource(string name,
string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Asset catalog entry name for this resource. |
| path | Path to the source file to include in the asset catalog. |

### Description

Creates a file resource with the specified name and source file path.

Unity copies the file at `path` into the `UnityData.xcassets` catalog under `name`. Don't call [Resource.BindVariant](iOS.Resource.BindVariant.md) on a resource created with this constructor; doing so throws an exception.
