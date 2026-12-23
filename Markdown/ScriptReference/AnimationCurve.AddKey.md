---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationCurve.AddKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationCurve.AddKey.html"
source_sha256: 72831f16acdd298685960be7e29554e8ee18aecc14cb21956a63ecee5344b000
---

# [AnimationCurve](AnimationCurve.md).AddKey

## Declaration

```csharp
public int AddKey(float time,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| time | The time at which to add the key (horizontal axis in the curve graph). |
| value | The value for the key (vertical axis in the curve graph). |

### Returns

**int**
The index of the added key, or -1 if the key could not be added.

### Description

Add a new key to the curve.

Smooth tangents are automatically computed for the key.
Returns the index of the added key.
If no key could be added because there is already another keyframe at the same time -1 will be returned.  
  
Additional resources: [keys](AnimationCurve-keys.md) variable.

---

## Declaration

```csharp
public int AddKey(Keyframe key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The key to add to the curve. |

### Returns

**int**
The index of the added key, or -1 if the key could not be added.

### Description

Add a new key to the curve.

Returns the index of the added key.
If no key could be added because there is already another keyframe at the same time -1 will be returned.  
  
Additional resources: [keys](AnimationCurve-keys.md) variable, [Keyframe](Keyframe.md) struct.
