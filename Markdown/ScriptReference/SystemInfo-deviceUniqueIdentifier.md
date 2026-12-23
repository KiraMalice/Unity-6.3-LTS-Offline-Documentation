---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-deviceUniqueIdentifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-deviceUniqueIdentifier.html"
source_sha256: 0e573153d82e7ecf2cc56502fcb226db9f85eb28ec02768c483a6e7070bfa8a4
---

# [SystemInfo](SystemInfo.md).deviceUniqueIdentifier

## Declaration

```csharp
public static string deviceUniqueIdentifier;
```

### Description

A unique device identifier. It's guaranteed to be unique for every device (Read Only).

**iOS**: Uses [UIDevice.identifierForVendor](https://developer.apple.com/documentation/uikit/uidevice/1620059-identifierforvendor)  to generate a unique device identifier.  
  
 **macOS**: Uses [kIOPlatformUUIDKey](https://developer.apple.com/documentation/iokit/kioplatformuuidkey) to generate a unique device identifier.  
  
**Android:** `SystemInfo.deviceUniqueIdentifier` always returns the MD5 hash of [ANDROID\_ID](https://developer.android.com/reference/android/provider/Settings.Secure.html#ANDROID_ID).  
  
**Note:** Android 8.0 (API level 26) `ANDROID_ID` depends on the app signing key. The unsigned builds that are by default signed with a debug keystore typically have a different value than signed builds signed with a key provided in the Player settings. In addtion, when allowing  [Google Play to sign your app](https://developer.android.com/studio/publish/app-signing#app-signing-google-play), this value will be different depending on whether the built app is built locally (signed with the upload key) or downloaded from the Google Play (signed with the final key).  
  
**Linux Standalone**: Reads the unique device identifier value from:

- /etc/machine-id
- /var/lib/dbus/machine-id

If both files are present, Unity uses the value from `/etc/machine-id`. Unity reads `/var/lib/dbus/machine-id` only when `/etc/machine-id` is missing or empty. If neither file is available, Unity falls back to an MD5 hash of the machine's network interface addresses.  
  
 **Note:** Both files normally contain the same unique ID.  
  
**Windows Store Apps**: Uses `AdvertisingManager::AdvertisingId` for returning unique device identifier. If this option in **PC Settings** > **Privacy** > **Let apps use my advertising ID for experiences across apps** is disabled, Unity will fall back to `HardwareIdentification::GetPackageSpecificToken().Id`. **Note:** Turning this setting off will reset your ID.  
  
**Windows Standalone**: Returns a hash from the concatenation of strings taken from the following [Computer System Hardware Classes](https://msdn.microsoft.com/en-us/library/windows/desktop/aa389273(v=vs.85).aspx):

- Win32\_BaseBoard::SerialNumber
- Win32\_BIOS::SerialNumber
- Win32\_OperatingSystem::SerialNumber

Platforms that don't support this property, Unity will return [SystemInfo.unsupportedIdentifier](SystemInfo-unsupportedIdentifier.md).
