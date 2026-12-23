---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GlobalIllumination.LightmapperUtils.Extract.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GlobalIllumination.LightmapperUtils.Extract.html"
source_sha256: d134529f61122dff28abe039617328a912080dba70e8cab6038a37f17eca21bf
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [LightmapperUtils](Experimental.GlobalIllumination.LightmapperUtils.md).Extract

## Declaration

```csharp
public static Experimental.GlobalIllumination.LightMode Extract(LightmapBakeType baketype);
```

### Parameters

| Parameter | Description |
| --- | --- |
| baketype | The lights baketype. |

### Returns

**LightMode**
Returns the light's light mode.

### Description

Extracts informations from Lights.

---

## Declaration

```csharp
public static void Extract(Light l,
ref Experimental.GlobalIllumination.DirectionalLight dir);
```

## Declaration

```csharp
public static void Extract(Light l,
ref Experimental.GlobalIllumination.PointLight point);
```

## Declaration

```csharp
public static void Extract(Light l,
ref Experimental.GlobalIllumination.SpotLight spot);
```

## Declaration

```csharp
public static void Extract(Light l,
ref Experimental.GlobalIllumination.RectangleLight rect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| l | The input light. |
| dir | Extracts directional light information. |
| point | Extracts point light information. |
| spot | Extracts spot light information. |
| rect | Extracts rectangle light information. |

### Description

Extract type specific information from Lights.
