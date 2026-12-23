---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.ClearRenderTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.ClearRenderTarget.html"
source_sha256: 433cd3ed84f7228873de56e4af37aef94f9183e30cf3c725976b14685a8744df
---

# [CommandBuffer](Rendering.CommandBuffer.md).ClearRenderTarget

## Declaration

```csharp
public void ClearRenderTarget(bool clearDepth,
bool clearColor,
Color backgroundColor);
```

## Declaration

```csharp
public void ClearRenderTarget(bool clearDepth,
bool clearColor,
Color backgroundColor,
float depth);
```

## Declaration

```csharp
public void ClearRenderTarget(bool clearDepth,
bool clearColor,
Color backgroundColor,
float depth,
uint stencil);
```

## Declaration

```csharp
public void ClearRenderTarget(Rendering.RTClearFlags clearFlags,
Color backgroundColor,
float depth,
uint stencil);
```

## Declaration

```csharp
public void ClearRenderTarget(Rendering.RTClearFlags clearFlags,
Color[] backgroundColors,
float depth,
uint stencil);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clearDepth | Whether to clear both the depth buffer and the stencil buffer. |
| clearColor | Whether to clear the color buffer. |
| clearFlags | Which render targets to clear, defined using a bitwise OR combination of [RTClearFlags](Rendering.RTClearFlags.md) values. |
| backgroundColor | Color to clear with. All color targets specified in `clearFlags` are cleared to this color. |
| backgroundColors | Colors to clear with. If a subset of all color targets is selected using `clearFlags` then this array should be densely packed and its length should be equal to the total number of color targets selected. |
| depth | Depth to clear with (default is 1.0). |
| stencil | Stencil to clear with (default is 0). |

### Description

Adds a "clear render target" command.
