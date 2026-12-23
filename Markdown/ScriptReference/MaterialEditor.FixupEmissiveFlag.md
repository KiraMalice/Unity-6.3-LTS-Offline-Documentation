---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.FixupEmissiveFlag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.FixupEmissiveFlag.html"
source_sha256: 09e5df2035dbaf432c1863649b160096643285268a81c1ce66c38bcb40691193
---

# [MaterialEditor](MaterialEditor.md).FixupEmissiveFlag

## Declaration

```csharp
public static MaterialGlobalIlluminationFlags FixupEmissiveFlag(Color col,
MaterialGlobalIlluminationFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| col | Emission color. |
| flags | Current global illumination flag. |

### Returns

**MaterialGlobalIlluminationFlags**
The fixed up flag.

### Description

Returns a properly set global illlumination flag based on the passed in flag and the given color.

---

## Declaration

```csharp
public static void FixupEmissiveFlag(Material mat);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mat | The material to be fixed up. |

### Description

Properly sets up the globalIllumination flag on the given Material depending on the current flag's state and the material's emission property.
