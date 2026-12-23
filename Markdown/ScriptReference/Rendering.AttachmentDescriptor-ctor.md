---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AttachmentDescriptor-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AttachmentDescriptor-ctor.html"
source_sha256: f9a6e19ec5daa46e593bd6e2b70e02a35e1e10a7080085be520843fd46fc759a
---

# AttachmentDescriptor Constructor

## Declaration

```csharp
public AttachmentDescriptor(RenderTextureFormat format);
```

## Declaration

```csharp
public AttachmentDescriptor(Experimental.Rendering.GraphicsFormat format);
```

## Declaration

```csharp
public AttachmentDescriptor(RenderTextureFormat format,
Rendering.RenderTargetIdentifier target,
bool loadExistingContents,
bool storeResults,
bool resolve);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fmt | The format of this attachment. |

### Description

Create a AttachmentDescriptor to be used with RenderPass.
