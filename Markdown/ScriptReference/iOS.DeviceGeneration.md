---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.DeviceGeneration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.DeviceGeneration.html"
source_sha256: 3a9087533005e319bb12eb068ec5ec3acf88636a5711cd9ee94339cd8c0b371a
---

# DeviceGeneration

enumeration

## Declaration

```csharp

```

### Description

iOS device generation.

```csharp
using UnityEngine;
using UnityEngine.iOS;

public class DeviceGenerationExample : MonoBehaviour
{
    string m_DeviceGeneration = "Undefined";

    void Start()
    {
        // Check if the device running this is an "iPhone 14 Pro Max"
        if (Device.generation == DeviceGeneration.iPhone14ProMax)
        {
            m_DeviceGeneration = "iPhone 14 Pro Max";
        }
        
        // Check if the device running this is an 'iPad Mini (6th generation)"
        if (Device.generation == DeviceGeneration.iPadMini6Gen)
        {
            m_DeviceGeneration = "iPad Mini (6th generation)";
        }
        
        // Check if the device running this is an "iPod Touch (7th generation)"
        if (Device.generation == DeviceGeneration.iPodTouch7Gen)
        {
            m_DeviceGeneration = "iPod Touch (7th generation)";
        }

        // Check if the device running this is an unknown iPhone
        if (Device.generation == DeviceGeneration.iPhoneUnknown)
        {
            m_DeviceGeneration = "Unknown iPhone";
        }
        
        // Check if the device running this is an unknown iPad
        if (Device.generation == DeviceGeneration.iPadUnknown)
        {
            m_DeviceGeneration = "Unknown iPad";
        }
        
        // Check if the device running this is an unknown iPod Touch
        if (Device.generation == DeviceGeneration.iPodTouchUnknown)
        {
            m_DeviceGeneration = "Unknown iPod Touch";
        }
        
        // Output the device generation to the console/device log
        Debug.Log("Device generation: " + m_DeviceGeneration);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [iPhone](iOS.DeviceGeneration-iPhone.md) | iPhone, first generation. |
| [iPhone3G](iOS.DeviceGeneration-iPhone3G.md) | iPhone, second generation. |
| [iPhone3GS](iOS.DeviceGeneration-iPhone3GS.md) | iPhone, third generation. |
| [iPodTouch1Gen](iOS.DeviceGeneration-iPodTouch1Gen.md) | iPod Touch, first generation. |
| [iPodTouch2Gen](iOS.DeviceGeneration-iPodTouch2Gen.md) | iPod Touch, second generation. |
| [iPodTouch3Gen](iOS.DeviceGeneration-iPodTouch3Gen.md) | iPod Touch, third generation. |
| [iPad1Gen](iOS.DeviceGeneration-iPad1Gen.md) | iPad, first generation. |
| [iPhone4](iOS.DeviceGeneration-iPhone4.md) | iPhone, fourth generation. |
| [iPodTouch4Gen](iOS.DeviceGeneration-iPodTouch4Gen.md) | iPod Touch, fourth generation. |
| [iPad2Gen](iOS.DeviceGeneration-iPad2Gen.md) | iPad, second generation. |
| [iPhone4S](iOS.DeviceGeneration-iPhone4S.md) | iPhone, fifth generation. |
| [iPad3Gen](iOS.DeviceGeneration-iPad3Gen.md) | iPad, third generation. |
| [iPhone5](iOS.DeviceGeneration-iPhone5.md) | iPhone5. |
| [iPodTouch5Gen](iOS.DeviceGeneration-iPodTouch5Gen.md) | iPod Touch, fifth generation. |
| [iPadMini1Gen](iOS.DeviceGeneration-iPadMini1Gen.md) | iPad Mini, first generation. |
| [iPad4Gen](iOS.DeviceGeneration-iPad4Gen.md) | iPad, fourth generation. |
| [iPhone5C](iOS.DeviceGeneration-iPhone5C.md) | iPhone 5C. |
| [iPhone5S](iOS.DeviceGeneration-iPhone5S.md) | iPhone 5S. |
| [iPadAir1](iOS.DeviceGeneration-iPadAir1.md) | iPad Air. |
| [iPadMini2Gen](iOS.DeviceGeneration-iPadMini2Gen.md) | iPad Mini, second generation. |
| [iPhone6](iOS.DeviceGeneration-iPhone6.md) | iPhone 6. |
| [iPhone6Plus](iOS.DeviceGeneration-iPhone6Plus.md) | iPhone 6 plus. |
| [iPadMini3Gen](iOS.DeviceGeneration-iPadMini3Gen.md) | iPad Mini, third generation. |
| [iPadAir2](iOS.DeviceGeneration-iPadAir2.md) | iPad Air 2. |
| [iPhone6S](iOS.DeviceGeneration-iPhone6S.md) | iPhone 6S. |
| [iPhone6SPlus](iOS.DeviceGeneration-iPhone6SPlus.md) | iPhone 6S Plus. |
| [iPadPro1Gen](iOS.DeviceGeneration-iPadPro1Gen.md) | iPad Pro 12.9", first generation. |
| [iPadMini4Gen](iOS.DeviceGeneration-iPadMini4Gen.md) | iPad Mini, fourth generation. |
| [iPhoneSE1Gen](iOS.DeviceGeneration-iPhoneSE1Gen.md) | iPhone SE, first generation. |
| [iPadPro10Inch1Gen](iOS.DeviceGeneration-iPadPro10Inch1Gen.md) | iPad Pro 9.7", first generation. |
| [iPhone7](iOS.DeviceGeneration-iPhone7.md) | iPhone 7. |
| [iPhone7Plus](iOS.DeviceGeneration-iPhone7Plus.md) | iPhone 7 Plus. |
| [iPodTouch6Gen](iOS.DeviceGeneration-iPodTouch6Gen.md) | iPod Touch, sixth generation. |
| [iPad5Gen](iOS.DeviceGeneration-iPad5Gen.md) | iPad, fifth generation. |
| [iPadPro2Gen](iOS.DeviceGeneration-iPadPro2Gen.md) | iPad Pro 12.9", second generation. |
| [iPadPro10Inch2Gen](iOS.DeviceGeneration-iPadPro10Inch2Gen.md) | iPad Pro 10.5", second generation 10" iPad. |
| [iPhone8](iOS.DeviceGeneration-iPhone8.md) | iPhone 8. |
| [iPhone8Plus](iOS.DeviceGeneration-iPhone8Plus.md) | iPhone 8 Plus. |
| [iPhoneX](iOS.DeviceGeneration-iPhoneX.md) | iPhone X. |
| [iPhoneXS](iOS.DeviceGeneration-iPhoneXS.md) | iPhone XS. |
| [iPhoneXSMax](iOS.DeviceGeneration-iPhoneXSMax.md) | iPhone XSMax. |
| [iPhoneXR](iOS.DeviceGeneration-iPhoneXR.md) | iPhone XR. |
| [iPadPro11Inch](iOS.DeviceGeneration-iPadPro11Inch.md) | iPad Pro 11", first generation. |
| [iPadPro3Gen](iOS.DeviceGeneration-iPadPro3Gen.md) | iPad Pro 12.9", third generation. |
| [iPad6Gen](iOS.DeviceGeneration-iPad6Gen.md) | iPad, sixth generation. |
| [iPadAir3Gen](iOS.DeviceGeneration-iPadAir3Gen.md) | iPad Air, third generation. |
| [iPadMini5Gen](iOS.DeviceGeneration-iPadMini5Gen.md) | iPad Mini, fifth generation. |
| [iPhone11](iOS.DeviceGeneration-iPhone11.md) | iPhone 11. |
| [iPhone11Pro](iOS.DeviceGeneration-iPhone11Pro.md) | iPhone 11 Pro. |
| [iPhone11ProMax](iOS.DeviceGeneration-iPhone11ProMax.md) | iPhone 11 Pro Max. |
| [iPodTouch7Gen](iOS.DeviceGeneration-iPodTouch7Gen.md) | iPod Touch, seventh generation. |
| [iPad7Gen](iOS.DeviceGeneration-iPad7Gen.md) | iPad, seventh generation. |
| [iPhoneSE2Gen](iOS.DeviceGeneration-iPhoneSE2Gen.md) | iPhone SE, second generation. |
| [iPadPro11Inch2Gen](iOS.DeviceGeneration-iPadPro11Inch2Gen.md) | iPad Pro 11", second generation. |
| [iPadPro4Gen](iOS.DeviceGeneration-iPadPro4Gen.md) | iPad Pro 12.9", fourth generation. |
| [iPhone12Mini](iOS.DeviceGeneration-iPhone12Mini.md) | iPhone 12 Mini. |
| [iPhone12](iOS.DeviceGeneration-iPhone12.md) | iPhone 12. |
| [iPhone12Pro](iOS.DeviceGeneration-iPhone12Pro.md) | iPhone 12 Pro. |
| [iPhone12ProMax](iOS.DeviceGeneration-iPhone12ProMax.md) | iPhone 12 Pro Max. |
| [iPad8Gen](iOS.DeviceGeneration-iPad8Gen.md) | iPad, eighth generation. |
| [iPadAir4Gen](iOS.DeviceGeneration-iPadAir4Gen.md) | iPad Air, fourth generation. |
| [iPad9Gen](iOS.DeviceGeneration-iPad9Gen.md) | iPad, ninth generation. |
| [iPadMini6Gen](iOS.DeviceGeneration-iPadMini6Gen.md) | iPad Mini, sixth generation. |
| [iPhone13](iOS.DeviceGeneration-iPhone13.md) | iPhone 13. |
| [iPhone13Mini](iOS.DeviceGeneration-iPhone13Mini.md) | iPhone 13 Mini. |
| [iPhone13Pro](iOS.DeviceGeneration-iPhone13Pro.md) | iPhone 13 Pro. |
| [iPhone13ProMax](iOS.DeviceGeneration-iPhone13ProMax.md) | iPhone 13 Pro Max. |
| [iPadPro5Gen](iOS.DeviceGeneration-iPadPro5Gen.md) | iPad Pro 12.9", fifth generation. |
| [iPadPro11Inch3Gen](iOS.DeviceGeneration-iPadPro11Inch3Gen.md) | iPad Pro 11", third generation. |
| [iPhoneSE3Gen](iOS.DeviceGeneration-iPhoneSE3Gen.md) | iPhone SE, third generation. |
| [iPadAir5Gen](iOS.DeviceGeneration-iPadAir5Gen.md) | iPad Air, fifth generation. |
| [iPhone14](iOS.DeviceGeneration-iPhone14.md) | iPhone 14. |
| [iPhone14Plus](iOS.DeviceGeneration-iPhone14Plus.md) | iPhone 14 Plus. |
| [iPhone14Pro](iOS.DeviceGeneration-iPhone14Pro.md) | iPhone 14 Pro. |
| [iPhone14ProMax](iOS.DeviceGeneration-iPhone14ProMax.md) | iPhone 14 Pro Max. |
| [iPadPro6Gen](iOS.DeviceGeneration-iPadPro6Gen.md) | iPad Pro 12.9", sixth generation. |
| [iPadPro11Inch4Gen](iOS.DeviceGeneration-iPadPro11Inch4Gen.md) | iPad Pro 11", fourth generation. |
| [iPad10Gen](iOS.DeviceGeneration-iPad10Gen.md) | iPad, tenth generation. |
| [iPhone15](iOS.DeviceGeneration-iPhone15.md) | iPhone 15. |
| [iPhone15Plus](iOS.DeviceGeneration-iPhone15Plus.md) | iPhone 15 Plus. |
| [iPhone15Pro](iOS.DeviceGeneration-iPhone15Pro.md) | iPhone 15 Pro. |
| [iPhone15ProMax](iOS.DeviceGeneration-iPhone15ProMax.md) | iPhone 15 Pro Max. |
| [iPhone16](iOS.DeviceGeneration-iPhone16.md) | iPhone 16. |
| [iPhone16Plus](iOS.DeviceGeneration-iPhone16Plus.md) | iPhone 16 Plus. |
| [iPhone16Pro](iOS.DeviceGeneration-iPhone16Pro.md) | iPhone 16 Pro. |
| [iPhone16ProMax](iOS.DeviceGeneration-iPhone16ProMax.md) | iPhone 16 Pro Max. |
| [iPhone16e](iOS.DeviceGeneration-iPhone16e.md) | iPhone 16e. |
| [iPhone17](iOS.DeviceGeneration-iPhone17.md) | iPhone 17. |
| [iPhoneAir](iOS.DeviceGeneration-iPhoneAir.md) | iPhone Air. |
| [iPhone17Pro](iOS.DeviceGeneration-iPhone17Pro.md) | iPhone 17 Pro. |
| [iPhone17ProMax](iOS.DeviceGeneration-iPhone17ProMax.md) | iPhone 17 Pro Max. |
| [iPhone17e](iOS.DeviceGeneration-iPhone17e.md) | iPhone 17e. |
| [iPhone18Pro](iOS.DeviceGeneration-iPhone18Pro.md) | iPhone 18 Pro. |
| [iPhone18ProMax](iOS.DeviceGeneration-iPhone18ProMax.md) | iPhone 18 Pro Max. |
| [iPhoneDuo](iOS.DeviceGeneration-iPhoneDuo.md) | iPhone Duo. |
| [iPhoneUnknown](iOS.DeviceGeneration-iPhoneUnknown.md) | Yet unknown iPhone. |
| [iPadUnknown](iOS.DeviceGeneration-iPadUnknown.md) | Yet unknown iPad. |
| [iPodTouchUnknown](iOS.DeviceGeneration-iPodTouchUnknown.md) | Yet unknown iPod Touch. |
