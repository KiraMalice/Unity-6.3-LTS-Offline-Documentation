---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-maximumDeltaTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-maximumDeltaTime.html"
source_sha256: a728067eee13dd2aa9a1a45aaa8dd05b71776e22d60922b701f0ee6637d6ff07
---

# [Time](Time.md).maximumDeltaTime

## Declaration

```csharp
public static float maximumDeltaTime;
```

### Description

The maximum value of [Time.deltaTime](Time-deltaTime.md) in any given frame. This is a time in seconds that limits the increase of [Time.time](Time-time.md) between two frames.

When a very slow frame happens, maximumDeltaTime limits the value of [Time.deltaTime](Time-deltaTime.md) in the following frame to avoid undesirable side-effects from
very large deltaTime values.  
  
The recommended value depends on the desired characteristics of your application when frame hitches occur. maximumDeltaTime has these practical effects:

- Bounds the maximum number of times Unity executes [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) in a frame to maximumDeltaTime / fixedDeltaTime.
- Sets a limit on the value of [Time.deltaTime](Time-deltaTime.md) which is commonly used to drive dynamic parts of the application like player movement. This controls whether and how much the application stutters or speeds up after a frame hitch.

A low value of maximumDeltaTime might prevent a long series of frame hitches in applications with long [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) phases. In these cases, a long frame causes multiple
executions of FixedUpdate phases in the following frame, which causes another long frame and so on.  
  
**Important:** Unity enforces that maximumDeltaTime is always at least as large as [Time.fixedDeltaTime](Time-fixedDeltaTime.md).  
  
See [Time and Frame Rate Management](../Manual/managing-time-and-frame-rate.md) in the User Manual for more information about how this property relates to the other Time properties.
