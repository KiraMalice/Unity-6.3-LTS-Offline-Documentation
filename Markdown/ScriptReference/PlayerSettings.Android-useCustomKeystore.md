---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-useCustomKeystore.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-useCustomKeystore.html"
source_sha256: 0b87414cfd9daa6c569374121460d88c1d8290fee2a28e72f51ebf08f82d5369
---

# [PlayerSettings.Android](PlayerSettings.Android.md).useCustomKeystore

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool useCustomKeystore;
```

### Description

Enable application signing with a custom keystore.

When enabled, the Android application is signed with the key specified in [keyaliasName](PlayerSettings.Android-keyaliasName.md) from the keystore specified in [keystoreName](PlayerSettings.Android-keystoreName.md). When disabled, the application is signed with a debug key.  
  
The following code example demonstrates how to enable application signing with a custom keystore and configure keystore-specific settings.

```csharp
using UnityEngine;
using UnityEditor;

public class CustomKeystoreSample : MonoBehaviour
{
    [MenuItem("Build/Custom Keystore Sample")]
    public static void UseCustomKeystoreSample()
    {
        // Set useCustomKeystore value to true
        PlayerSettings.Android.useCustomKeystore = true;
        // Log the useCustomKeystore value
        Debug.Log($"useCustomKeystore: {PlayerSettings.Android.useCustomKeystore}");
        
        // Sign in settings
        // Set keyaliasName
        PlayerSettings.Android.keyaliasName = "keyalias";
        // Log the keyalias name
        Debug.Log($"keyaliasName: {PlayerSettings.Android.keyaliasName}");
        
        // Set keyaliasPass
        PlayerSettings.Android.keyaliasPass = "keyAliasPass";
        // Log the keyalias password
        Debug.Log($"keyaliasPass: {PlayerSettings.Android.keyaliasPass}");
        
        // Set keystoreName
        PlayerSettings.Android.keystoreName = "keystoreName";
        // Log the keystore name
        Debug.Log($"keystoreName: {PlayerSettings.Android.keystoreName}");
        
        // Set keystorePass
        PlayerSettings.Android.keystorePass = "keyStorePass";
        // Log the keystore password
        Debug.Log($"keystorePass: {PlayerSettings.Android.keystorePass}");
    }
}
```
