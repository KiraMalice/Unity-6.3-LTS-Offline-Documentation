---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.ExtractStackTraceNoAlloc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.ExtractStackTraceNoAlloc.html"
source_sha256: 9ec4dbed55746dec59b701a447c51095431f1dcc1f05986c402e6f65f28f22a8
---

# [Debug](Debug.md).ExtractStackTraceNoAlloc

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static int ExtractStackTraceNoAlloc(byte* buffer,
int bufferMax,
string projectFolder);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buffer | Target buffer to receive the callstack text |
| bufferMax | Max number of bytes to write |
| projectFolder | Project folder path, to clean up path names |

### Description

Populate an unmanaged buffer with the current managed call stack as a sequence of UTF-8 bytes, without allocating GC memory. Returns the number of bytes written into the buffer.
