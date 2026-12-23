---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetFloat.html"
source_sha256: 12a8634f840c3dfc2c1565e0901d090d417bfc95eaddf2c072958e5ca922f097
---

# [VisualEffect](VFX.VisualEffect.md).SetFloat

## Declaration

```csharp
public void SetFloat(int nameID,
float f);
```

## Declaration

```csharp
public void SetFloat(string name,
float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| f | The new float value. |

### Description

Sets the value of a float property exposed in the blackboard.

Automatically changes overridden state for this property to true.

```csharp
using UnityEngine;
using UnityEngine.VFX;

class SetFloatExample : MonoBehaviour
{
    [SerializeField] VisualEffect m_Vfx;
    [SerializeField] float m_Frequency = 1f;
    [SerializeField] float m_Phase = 0f;

    static readonly int k_MyValuePropertyNameID = Shader.PropertyToID("MyValueProperty");

    void Update()
    {
        m_Vfx.SetFloat(k_MyValuePropertyNameID, Mathf.Cos(Time.time * m_Frequency + m_Phase));
    }
}
```
