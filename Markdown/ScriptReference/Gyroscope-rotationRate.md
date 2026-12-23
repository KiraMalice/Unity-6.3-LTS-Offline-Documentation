---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gyroscope-rotationRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gyroscope-rotationRate.html"
source_sha256: b684d2c186153465c6a6dc1ef1a49b119ac7fd478b055f4c9e22661df4a68f92
---

# [Gyroscope](Gyroscope.md).rotationRate

## Declaration

```csharp
public Vector3 rotationRate;
```

### Description

Returns rotation rate as measured by the device's gyroscope.

The rotation rate is given as a Vector3 representing the speed of rotation around each of the three
axes in radians per second. This is the value as it is reported by the gyroscope hardware - a more
accurate measurement that has been processed to remove "bias" can be obtained with the
[rotationRateUnbiased](Gyroscope-rotationRateUnbiased.md) property.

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
        if (Input.gyro.rotationRate.y > shakeSpeed && !audioSource.isPlaying)
            audioSource.PlayOneShot(shakeSound);
    }
}
```
