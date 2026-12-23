---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-processorManufacturer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-processorManufacturer.html"
source_sha256: 1c83e375f2cab5cc703c805ce4fb582534ae638150e56fc246df9797c4cc0945
---

# [SystemInfo](SystemInfo.md).processorManufacturer

## Declaration

```csharp
public static string processorManufacturer;
```

### Description

Specifies the manufacturer name of the processor in the user's device (Read Only).

With `SystemInfo.processorManufacturer` and [SystemInfo.processorModel](SystemInfo-processorModel.md) values, you can categorize the devices running Unity applications to gather accurate performance metrics. You can use this data to test and optimize your application for improved performance.  
  
Returns `unknown` on platforms that do not support this property.  
  
**Note**: On Android, this property is supported on API level 32 and later.  
  
Additional resources: [SystemInfo.processorModel](SystemInfo-processorModel.md)

```csharp
using UnityEngine;
using TMPro;
public class NewBehaviourScript : MonoBehaviour
{
    public TMP_Text DisplayText;
    private string _processorManufacturer;

    void Start()
    {
        _processorManufacturer = SystemInfo.processorManufacturer;
        DisplayText.text = _processorManufacturer;
    }
}
```
