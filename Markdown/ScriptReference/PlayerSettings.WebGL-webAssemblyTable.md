---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-webAssemblyTable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-webAssemblyTable.html"
source_sha256: 281344a99bf0304f7494b6110a1b657e86cdc9e0605e7f1e0ab0dc49e0526176
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).webAssemblyTable

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool webAssemblyTable;
```

### Description

If enabled, targets the `WebAssembly.Table` language feature, which results in faster JS-Wasm interop and faster build times. `WebAssembly.Table` is not backwards compatible with the older `dynCalls` interop model. If disabled, Unity targets the old deprecated Emscripten `-sDYNCALLS` flag for backwards compatibility with older Unity Web platform JS plugin code. It is recommended to enable this option for new projects that do not utilize any older incompatible JavaScript plugins, and when you prefer fast build iteration times, and to disable it if utilizing `.jslib` files that rely on the older `dynCall()` mechanism.
