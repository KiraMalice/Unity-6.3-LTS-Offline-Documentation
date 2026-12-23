---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-activeQualityLevelChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-activeQualityLevelChanged.html"
source_sha256: 8ea3ac5dda8c37979f582b3baef0206ad608c037c5fa222c8256ead670ef88ac
---

# [QualitySettings](QualitySettings.md).activeQualityLevelChanged

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | If the current Quality level is being changed this callback will be raised. |

### Description

Delegate that you can use to invoke custom code when Unity changes the current Quality Level.

Parameters are the previous Quality Level and the new Quality Level.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        QualitySettings.activeQualityLevelChanged += QualitySettings_activeQualityLevelChanged;
    }

    private void QualitySettings_activeQualityLevelChanged(int previousQuality, int currentQuality)
    {
        // Put the code that you want to execute everytime the Quality used is changed
        Debug.Log($"Quality Level has been changed from {QualitySettings.names[previousQuality]} to {QualitySettings.names[currentQuality]}");
    }

    void OnDestroy()
    {
        QualitySettings.activeQualityLevelChanged -= QualitySettings_activeQualityLevelChanged;
    }
}
```
