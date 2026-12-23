---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen.GetDisplayLayout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen.GetDisplayLayout.html"
source_sha256: 053aa62cb023639055e3850dbf0a72a7cf9549c9ce8dd45977325d9d5e0d178f
---

# [Screen](Screen.md).GetDisplayLayout

## Declaration

```csharp
public static void GetDisplayLayout(List<DisplayInfo> displayLayout);
```

### Parameters

| Parameter | Description |
| --- | --- |
| displayLayout | Connected display information. |

### Description

Retrieves layout information about connected displays such as names, resolutions, and refresh rates.

This API does not allocate managed memory outside of the Editor. You can call this method without generating garbage or triggering the garbage collector. It is only supported on Linux, macOS, and Windows platforms.  
  
Additional resources: [DisplayInfo](DisplayInfo.md), [Screen.GetDisplayLayout](Device.Screen.GetDisplayLayout.md)
