---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.RequestAdvertisingIdentifierAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.RequestAdvertisingIdentifierAsync.html"
source_sha256: db43a2b1b1211314f18b6201ed99c0d5d4d99d4bfcef513695292c312c811559
---

# [Application](Application.md).RequestAdvertisingIdentifierAsync

## Declaration

```csharp
public static bool RequestAdvertisingIdentifierAsync(Application.AdvertisingIdentifierCallback delegateMethod);
```

### Parameters

| Parameter | Description |
| --- | --- |
| delegateMethod | Delegate method. |

### Returns

**bool**
Returns true if successful, and false for platforms which do not support Advertising Identifiers. In this case, the delegate method is not invoked.

### Description

Request an advertising ID for iOS and UWP.

```csharp
using System;
using UnityEngine;

public class SampleBehaviour : MonoBehaviour
{
    public void Start()
    {
        Application.RequestAdvertisingIdentifierAsync(
            (string advertisingId, bool trackingEnabled, string error) =>
            { Debug.Log("advertisingId " + advertisingId + " " + trackingEnabled + " " + error); }
        );
    }
}
```
