---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-processorModel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-processorModel.html"
source_sha256: d4642e94e4a7ca5d66bac685af0136384cde2db56f20bbbf042479436fae84a0
---

# [SystemInfo](SystemInfo.md).processorModel

## Declaration

```csharp
public static string processorModel;
```

### Description

Specifies the model name of the processor in the user's device (Read Only).

With `SystemInfo.processorModel` and [SystemInfo.processorManufacturer](SystemInfo-processorManufacturer.md) values, you can categorize the devices running Unity applications to gather accurate performance metrics. You can use this data to test and optimize your application for improved performance.  
  
Returns `unknown` on platforms that do not support this property.  
  
**Note**: On Android, this property is supported on API level 32 and later.  
  
Additional resources: [SystemInfo.processorManufacturer](SystemInfo-processorManufacturer.md)

```csharp
using UnityEngine;
using TMPro;
public class NewBehaviourScript : MonoBehaviour
{
    public TMP_Text DisplayText;
    private string _processorModel;

    void Start()
    {
        _processorModel = SystemInfo.processorModel;
        DisplayText.text = _processorModel;
    }
}
```
