---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-graphicsMultiThreaded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-graphicsMultiThreaded.html"
source_sha256: 79048fffc3f46b2a4359477b9aa9bea810825399a894ab73fd3272118d199e89
---

# [SystemInfo](SystemInfo.md).graphicsMultiThreaded

## Declaration

```csharp
public static bool graphicsMultiThreaded;
```

### Description

Is graphics device using multi-threaded rendering (Read Only)?

On many platforms Unity can use multi-threaded rendering, where actual calls to underlying graphics API are
done on a separate thread. Normally you do not have to worry about this, except if you're making native code
rendering plugins. In that case, you need to make sure your plugin also does rendering calls on the right
thread; use [GL.IssuePluginEvent](GL.IssuePluginEvent.md) for that.  
  
Additional resources: [GL.IssuePluginEvent](GL.IssuePluginEvent.md), [Native Plugin Interface](../Manual/native-plugin-interface.md).
