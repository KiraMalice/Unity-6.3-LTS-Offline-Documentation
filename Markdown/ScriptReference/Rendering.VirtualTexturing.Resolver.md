---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VirtualTexturing.Resolver.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VirtualTexturing.Resolver.html"
source_sha256: aaee06dcebe5f824e17ee0bd14398cdc968e4574e468b83e102ec855edfaeda1
---

Virtual Texturing is experimental and not ready for production use. The feature and documentation might be changed or removed in the future.

# Resolver

class in
UnityEngine.Rendering.VirtualTexturing

/

Implemented in:[UnityEngine.VirtualTexturingModule](UnityEngine.VirtualTexturingModule.md)

## Declaration

```csharp

```

### Description

Class responsable for virtual texturing feedback analysis.

This class is responsible for performing a GPU->CPU readback (asyncronous) and starting the feedback analysis.

### Properties

| Property | Description |
| --- | --- |
| [CurrentHeight](Rendering.VirtualTexturing.Resolver.CurrentHeight.md) | >Height of the texture that the internal buffers can hold. |
| [CurrentWidth](Rendering.VirtualTexturing.Resolver.CurrentWidth.md) | Width of the texture that the internal buffers can hold. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Resolver](Rendering.VirtualTexturing.Resolver-ctor.md) | Create a new VirtualTextureResolver object. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Rendering.VirtualTexturing.Resolver.Dispose.md) | Disposes this object. |
| [Process](Rendering.VirtualTexturing.Resolver.Process.md) | Process the passed in feedback texture. |
| [UpdateSize](Rendering.VirtualTexturing.Resolver.UpdateSize.md) | Update the internal buffers. |
