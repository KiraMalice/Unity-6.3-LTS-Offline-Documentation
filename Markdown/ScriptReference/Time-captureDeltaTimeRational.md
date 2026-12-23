---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-captureDeltaTimeRational.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-captureDeltaTimeRational.html"
source_sha256: 17c99c6086ed15a47b5f491f1a491136f6bf011d7dfa5edc6d7ff768d317e50e
---

# [Time](Time.md).captureDeltaTimeRational

## Declaration

```csharp
public static Unity.IntegerTime.RationalTime captureDeltaTimeRational;
```

### Description

Slows your application’s playback time to allow Unity to save screenshots in between frames.

Same as captureDeltaTime but using a RationalTime representation.
The returned timeAsRational shares the same discretization increment value (TicksPerSecond).
Setting it to a value of 0 or invalid restores the normal Unity time management.
