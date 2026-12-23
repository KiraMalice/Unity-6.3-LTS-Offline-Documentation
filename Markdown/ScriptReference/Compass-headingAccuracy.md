---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compass-headingAccuracy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compass-headingAccuracy.html"
source_sha256: 3f111be88cc2d07641b7b13d034a7d57e5a2e67a579d590c9f0ee78a7eb61091
---

# [Compass](Compass.md).headingAccuracy

## Declaration

```csharp
public float headingAccuracy;
```

### Description

Accuracy of heading reading in degrees.

Negative value means unreliable reading. If accuracy is not supported or not available, 0 is returned.
Not all platforms support this precise accuracy, so the value may vary between few constant values.
