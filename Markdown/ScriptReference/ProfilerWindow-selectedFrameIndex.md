---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ProfilerWindow-selectedFrameIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ProfilerWindow-selectedFrameIndex.html"
source_sha256: 0d2e84ab583cef242e5ecf185938ef57386b679592ee7692a14097d723eb1ce9
---

# [ProfilerWindow](ProfilerWindow.md).selectedFrameIndex

## Declaration

```csharp
public long selectedFrameIndex;
```

### Description

The zero-based index of the frame currently selected in the Profiler Window.

To change the currently selected frame in the Profiler window, set this index to any value between and including [ProfilerWindow.firstAvailableFrameIndex](ProfilerWindow-firstAvailableFrameIndex.md) and [ProfilerWindow.lastAvailableFrameIndex](ProfilerWindow-lastAvailableFrameIndex.md). When this property is set to a value outside of that range, or smaller than 0, Unity will throw an ArgumentOutOfRangeException.  
  
If no frames are shown in the Profiler Window this index will be -1.  
  
Note: Since the Profiler Window shows the current selected frame as a 1 based index, this value will be n-1 of whatever the value the Profiler Window shows.
