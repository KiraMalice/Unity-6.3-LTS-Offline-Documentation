---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AttachmentDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AttachmentDescriptor.html"
source_sha256: c36f8a46b1ff2896d453fc24801f703c41fc66bce82e0addc7d81c7f4ccf2a7a
---

# AttachmentDescriptor

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A declaration of a single color or depth rendering surface to be attached into a RenderPass.

A AttachmentDescriptor object identifies a single color or depth rendering surface that can be used with a RenderPass. Note that the AttachmentDescriptor object derives from UnityEngine.Object so they do not get garbage collected like normal C# objects. Instead, they are only GC'd when unloading a Scene or when Resources.UnloadUnusedAssets() is called. Therefore do not create these objects each frame: Instead, create these objects in the constructor of your rendering class, and reuse those objects each frame.

### Properties

| Property | Description |
| --- | --- |
| [clearColor](Rendering.AttachmentDescriptor-clearColor.md) | The currently assigned clear color for this attachment. Default is black. |
| [clearDepth](Rendering.AttachmentDescriptor-clearDepth.md) | Currently assigned depth clear value for this attachment. Default value is 1.0. |
| [clearStencil](Rendering.AttachmentDescriptor-clearStencil.md) | Currently assigned stencil clear value for this attachment. Default is 0. |
| [format](Rendering.AttachmentDescriptor-format.md) | The format of this attachment. |
| [graphicsFormat](Rendering.AttachmentDescriptor-graphicsFormat.md) | The GraphicsFormat of this attachment. To use in place of format. |
| [loadAction](Rendering.AttachmentDescriptor-loadAction.md) | The load action to be used on this attachment when the RenderPass starts. |
| [loadStoreTarget](Rendering.AttachmentDescriptor-loadStoreTarget.md) | The surface to use as the backing storage for this AttachmentDescriptor. |
| [resolveTarget](Rendering.AttachmentDescriptor-resolveTarget.md) | When the renderpass that uses this attachment ends, resolve the MSAA surface into the given target. |
| [storeAction](Rendering.AttachmentDescriptor-storeAction.md) | The store action to use with this attachment when the RenderPass ends. Only used when either ConfigureTarget or ConfigureResolveTarget has been called. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AttachmentDescriptor](Rendering.AttachmentDescriptor-ctor.md) | Create a AttachmentDescriptor to be used with RenderPass. |

### Public Methods

| Method | Description |
| --- | --- |
| [ConfigureClear](Rendering.AttachmentDescriptor.ConfigureClear.md) | When the RenderPass starts, clear this attachment into the color or depth/stencil values given (depending on the format of this attachment). Changes loadAction to RenderBufferLoadAction.Clear. |
| [ConfigureResolveTarget](Rendering.AttachmentDescriptor.ConfigureResolveTarget.md) | When the renderpass that uses this attachment ends, resolve the MSAA surface into the given target. |
| [ConfigureTarget](Rendering.AttachmentDescriptor.ConfigureTarget.md) | Binds this AttachmentDescriptor to the given target surface. |
