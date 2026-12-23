---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect-playRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect-playRate.html"
source_sha256: fe7affa0202bc6dab97f34663f984105cf1ec05c3e21cbacaef5e09d074f37e4
---

# [VisualEffect](VFX.VisualEffect.md).playRate

## Declaration

```csharp
public float playRate;
```

### Description

A multiplier that Unity applies to the delta time when it updates the VisualEffect. The default value is 1.0f.

To play the visual effect faster than normal, set this property to a value greater than 1.0f. To play the visual effect slower than normal, set this property to a value between 0.0f and 1.0f.
Unity does not serialize this property. This means that, after loading, it automatically resets to the default value.
