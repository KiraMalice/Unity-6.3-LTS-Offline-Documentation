---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.LicenseInformation.PurchaseApp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.LicenseInformation.PurchaseApp.html"
source_sha256: 145e462e14d6a2c2dfa55f511a259daf887db155696f772ef6afeda6f3fd7999
---

# [LicenseInformation](Windows.LicenseInformation.md).PurchaseApp

## Declaration

```csharp
public static string PurchaseApp();
```

### Returns

**string**
Purchase receipt.

### Description

Attempts to purchase the app if it is in installed in trial mode.

Calling this pops up a dialog for the user asking whether they want to buy the application. If the user buys the application, returns a valid purchase receipt string. Otherwise, returns an empty string.

```csharp
using UnityEngine;
using UnityEngine.Windows;

class MyMonoBehaviour : MonoBehaviour
{
    string m_Receipt;

    void OnGUI()
    {
        if (LicenseInformation.isOnAppTrial)
        {
            if (GUI.Button(new Rect(10, 10, 100, 40), "Buy full version"))
            {
                m_Receipt = LicenseInformation.PurchaseApp();
            }
        }
        else
        {
            GUI.Label(new Rect(10, 10, 100, 40), "You have full application version installed");
        }
    }
}
```
