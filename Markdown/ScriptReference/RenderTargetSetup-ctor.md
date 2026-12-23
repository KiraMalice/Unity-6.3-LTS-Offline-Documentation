---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTargetSetup-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTargetSetup-ctor.html"
source_sha256: 08e0a804a86ebdae3cfc683c5c12e5c5c3acdef45d650a390f2def767876c6d4
---

# RenderTargetSetup Constructor

## Declaration

```csharp
public RenderTargetSetup(RenderBuffer color,
RenderBuffer depth);
```

## Declaration

```csharp
public RenderTargetSetup(RenderBuffer color,
RenderBuffer depth,
int mipLevel);
```

## Declaration

```csharp
public RenderTargetSetup(RenderBuffer color,
RenderBuffer depth,
int mipLevel,
CubemapFace face);
```

## Declaration

```csharp
public RenderTargetSetup(RenderBuffer[] color,
RenderBuffer depth);
```

## Declaration

```csharp
public RenderTargetSetup(RenderBuffer[] color,
RenderBuffer depth,
int mipLevel);
```

## Declaration

```csharp
public RenderTargetSetup(RenderBuffer[] color,
RenderBuffer depth,
int mip,
CubemapFace face);
```

### Parameters

| Parameter | Description |
| --- | --- |
| color | Color Buffer(s) to set. |
| depth | Depth Buffer to set. |
| mipLevel | Mip Level to render to. |
| face | Cubemap face to render to. |

### Description

Constructs RenderTargetSetup.
