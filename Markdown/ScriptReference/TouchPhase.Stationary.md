---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchPhase.Stationary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchPhase.Stationary.html"
source_sha256: 876d46e708c0ef5cc80d061b4e062185931003e84f1c715ced6762b35b6ddf5d
---

# [TouchPhase](TouchPhase.md).Stationary

## Declaration

```csharp

```

### Description

A finger is touching the screen but hasn't moved.

A touch enters this phase when it stays on the screen but its position doesn't change between frames. The threshold that separates a stationary touch from a [Moved](TouchPhase.Moved.md) touch is platform-dependent and isn't an exact zero-distance test. Platforms that use Unity's built-in touch emulation, such as Android, keep a touch stationary until it moves more than a small distance. On iOS, the operating system reports this phase directly.
