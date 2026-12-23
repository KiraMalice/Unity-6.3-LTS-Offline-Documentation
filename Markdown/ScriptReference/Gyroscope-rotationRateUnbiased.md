---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gyroscope-rotationRateUnbiased.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gyroscope-rotationRateUnbiased.html"
source_sha256: 30d711524e28bddf5ac26c3866f8d959867b4c9d4819ce3dc1159347114e0802
---

# [Gyroscope](Gyroscope.md).rotationRateUnbiased

## Declaration

```csharp
public Vector3 rotationRateUnbiased;
```

### Description

Returns unbiased rotation rate as measured by the device's gyroscope.

The rotation rate is given as a Vector3 representing the speed of rotation around each of the three
axes in radians per second. This value has been processed to remove "bias" and give a more accurate
measurement. The raw value reported by the gyroscope hardware can be obtained with the
[rotationRate](Gyroscope-rotationRate.md) property.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public float shakeSpeed;
    public AudioClip shakeSound;
    AudioSource audioSource;

    void Start()
    {
        audioSource = GetComponent<AudioSource>();
    }

    void Update()
    {
        if (Input.gyro.rotationRateUnbiased.y > shakeSpeed && !audioSource.isPlaying)
            audioSource.PlayOneShot(shakeSound);
    }
}
```
