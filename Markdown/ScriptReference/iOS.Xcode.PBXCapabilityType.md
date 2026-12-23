---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXCapabilityType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXCapabilityType.html"
source_sha256: 5a6301721d72074d2476fc2a0a51fbe18b372b402d76efa8b48b0a371e46c149
---

# PBXCapabilityType

class in
UnityEditor.iOS.Xcode

## Declaration

```csharp

```

### Description

Represents the capability types you can configure in a PBXProject.

```csharp
using System.Collections;
using System.Collections.Generic;
using System.IO;
using UnityEngine;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

public class Sample_AddCapability  
{
    [PostProcessBuild]
    public static void OnPostprocessBuild(BuildTarget buildTarget, string pathToBuiltProject)
    {

        // Stop processing if build target is not iOS
        if (buildTarget != BuildTarget.iOS)
            return;

        // Initialize PBXProject
        string projectPath = PBXProject.GetPBXProjectPath(pathToBuiltProject);

        PBXProject pbxProject = new PBXProject();
        pbxProject.ReadFromFile(projectPath);

        // Get GUIDs for UnityFramework and Main targets
        string mainTargetGuid = pbxProject.GetUnityMainTargetGuid();
        string unityFrameworkTargetGuid = pbxProject.GetUnityFrameworkTargetGuid();


        // Create an entitlements file for your capability
        string entitlementsFileName = "Example.entitlements";

        PlistDocument plistDocument = new PlistDocument();
        plistDocument.Create();

        PlistElementDict rootDict = plistDocument.root;
        rootDict.SetString("com.apple.developer.applesignin", "Default");

        plistDocument.WriteToFile(Path.Combine(pathToBuiltProject, entitlementsFileName));

        // Add 'Sign in with Apple' capability to the proejct with the entitlements file specified
        pbxProject.AddCapability(mainTargetGuid, PBXCapabilityType.SignInWithApple, entitlementsFileName);

        // Apply changes to the pbxproj file
        pbxProject.WriteToFile(projectPath);
    }

}
```

### Static Properties

| Property | Description |
| --- | --- |
| [AccessWiFiInformation](iOS.Xcode.PBXCapabilityType.AccessWiFiInformation.md) | Definition of the Access WiFi Information capability requirements. |
| [AppAttest](iOS.Xcode.PBXCapabilityType.AppAttest.md) | Definition of the App Attest capability requirements. |
| [AppGroups](iOS.Xcode.PBXCapabilityType.AppGroups.md) | Definition of the App Groups capability requirements. |
| [ApplePay](iOS.Xcode.PBXCapabilityType.ApplePay.md) | Definition of the Apple Pay capability requirements. |
| [ApplePayLaterMerchandising](iOS.Xcode.PBXCapabilityType.ApplePayLaterMerchandising.md) | Definition of the Apple Pay Later Merchandising capability requirements. |
| [AppTransportSecurityException](iOS.Xcode.PBXCapabilityType.AppTransportSecurityException.md) | Definition of the App Transport Security Exception capability requirements. |
| [AssociatedDomains](iOS.Xcode.PBXCapabilityType.AssociatedDomains.md) | Definition of the Associated Domains capability requirements. |
| [AutoFillCredentialProvider](iOS.Xcode.PBXCapabilityType.AutoFillCredentialProvider.md) | Definition of the Auto Fill Credential Provider capability requirements. |
| [BackgroundModes](iOS.Xcode.PBXCapabilityType.BackgroundModes.md) | Definition of the Background Modes capability requirements. |
| [ClassKit](iOS.Xcode.PBXCapabilityType.ClassKit.md) | Definition of the ClassKit capability requirements. |
| [CommunicationNotifications](iOS.Xcode.PBXCapabilityType.CommunicationNotifications.md) | Definition of the Communication Notifications capability requirements. |
| [DataProtection](iOS.Xcode.PBXCapabilityType.DataProtection.md) | Definition of the Data Protection capability requirements. |
| [ExtendedVirtualAddressing](iOS.Xcode.PBXCapabilityType.ExtendedVirtualAddressing.md) | Definition of the Extended Virtual Addressing capability requirements. |
| [FamilyControls](iOS.Xcode.PBXCapabilityType.FamilyControls.md) | Definition of the Family Controls capability requirements. |
| [FileProviderTestingMode](iOS.Xcode.PBXCapabilityType.FileProviderTestingMode.md) | Definition of the File Provider Testing Mode capability requirements. |
| [Fonts](iOS.Xcode.PBXCapabilityType.Fonts.md) | Definition of the Fonts capability requirements. |
| [GameCenter](iOS.Xcode.PBXCapabilityType.GameCenter.md) | Definition of the GameCenter capability requirements. |
| [GameControllers](iOS.Xcode.PBXCapabilityType.GameControllers.md) | Definition of the Game Controllers capability requirements. |
| [GameControllersTVOS](iOS.Xcode.PBXCapabilityType.GameControllersTVOS.md) | Definition of the tvOS Game Controller capability requirements. |
| [GroupActivities](iOS.Xcode.PBXCapabilityType.GroupActivities.md) | Definition of the Group Activities capability requirements. |
| [HealthKit](iOS.Xcode.PBXCapabilityType.HealthKit.md) | Definition of the HealthKit capability requirements. |
| [HealthKitEstimateRecalibration](iOS.Xcode.PBXCapabilityType.HealthKitEstimateRecalibration.md) | Definition of the HealthKit Estimate Recalibration capability requirements. |
| [HomeKit](iOS.Xcode.PBXCapabilityType.HomeKit.md) | Definition of the HomeKit capability requirements. |
| [Hotspot](iOS.Xcode.PBXCapabilityType.Hotspot.md) | Definition of the Hotspot capability requirements. |
| [iCloud](iOS.Xcode.PBXCapabilityType-iCloud.md) | Definition of the iCloud capability requirements. |
| [InAppPurchase](iOS.Xcode.PBXCapabilityType.InAppPurchase.md) | Definition of the In-App Purchase capability requirements. |
| [IncreasedMemoryLimit](iOS.Xcode.PBXCapabilityType.IncreasedMemoryLimit.md) | Definition of the Increased Memory Limit capability requirements. |
| [InterAppAudio](iOS.Xcode.PBXCapabilityType.InterAppAudio.md) | Definition of the Inter-App Audio capability requirements. |
| [JournalingSuggestions](iOS.Xcode.PBXCapabilityType.JournalingSuggestions.md) | Definition of the Journaling Suggestions capability requirements. |
| [KeychainSharing](iOS.Xcode.PBXCapabilityType.KeychainSharing.md) | Definition of the Keychain Sharing capability requirements. |
| [ManagedAppInstallationUI](iOS.Xcode.PBXCapabilityType.ManagedAppInstallationUI.md) | Definition of the Managed App Installation UI capability requirements. |
| [ManageThreadNetworkCredentials](iOS.Xcode.PBXCapabilityType.ManageThreadNetworkCredentials.md) | Definition of the Manage Thread Network Credentials capability requirements. |
| [Maps](iOS.Xcode.PBXCapabilityType.Maps.md) | Definition of the Maps capability requirements. |
| [MatterAllowSetupPayload](iOS.Xcode.PBXCapabilityType.MatterAllowSetupPayload.md) | Definition of the Matter Allow Setup Payload capability requirements. |
| [MDMManagedAssociatedDomains](iOS.Xcode.PBXCapabilityType.MDMManagedAssociatedDomains.md) | Definition of the MDM Managed Associated Domains capability requirements. |
| [MessagesCollaboration](iOS.Xcode.PBXCapabilityType.MessagesCollaboration.md) | Definition of the Messages Collaboration capability requirements. |
| [Multipath](iOS.Xcode.PBXCapabilityType.Multipath.md) | Definition of the Multipath capability requirements. |
| [NearFieldCommunication](iOS.Xcode.PBXCapabilityType.NearFieldCommunication.md) | Definition of the Near Field Communication (NFC) Tag Reading capability requirements. |
| [NetworkExtensions](iOS.Xcode.PBXCapabilityType.NetworkExtensions.md) | Definition of the Network Extensions capability requirements. |
| [NetworkSlicing5G](iOS.Xcode.PBXCapabilityType.NetworkSlicing5G.md) | Definition of the 5G Network Slicing capability requirements. |
| [PersonalVPN](iOS.Xcode.PBXCapabilityType.PersonalVPN.md) | Definition of the Personal VPN capability requirements. |
| [PushNotifications](iOS.Xcode.PBXCapabilityType.PushNotifications.md) | Definition of the Push Notifications capability requirements. |
| [PushToTalk](iOS.Xcode.PBXCapabilityType.PushToTalk.md) | Definition of the Push To Talk capability requirements. |
| [SensitiveContentAnalysis](iOS.Xcode.PBXCapabilityType.SensitiveContentAnalysis.md) | Definition of the Sensitive Content Analysis capability requirements. |
| [ShallowDepthAndPressure](iOS.Xcode.PBXCapabilityType.ShallowDepthAndPressure.md) | Definition of the Shallow Depth And Pressure capability requirements. |
| [SharedWithYou](iOS.Xcode.PBXCapabilityType.SharedWithYou.md) | Definition of the Shared With You capability requirements. |
| [SignInWithApple](iOS.Xcode.PBXCapabilityType.SignInWithApple.md) | Definition of the Sign in with Apple capability requirements. |
| [Siri](iOS.Xcode.PBXCapabilityType.Siri.md) | Definition of the Siri capability requirements. |
| [SustainedExecution](iOS.Xcode.PBXCapabilityType.SustainedExecution.md) | Definition of the Sustained Execution capability requirements. |
| [TapToPresentIDOniPhone](iOS.Xcode.PBXCapabilityType.TapToPresentIDOniPhone.md) | Definition of the Tap to Present ID on iPhone (Display Only) capability requirements. |
| [TimeSensitiveNotifications](iOS.Xcode.PBXCapabilityType.TimeSensitiveNotifications.md) | Definition of the Time Sensitive Notifications capability requirements. |
| [Wallet](iOS.Xcode.PBXCapabilityType.Wallet.md) | Definition of the Wallet capability requirements. |
| [WeatherKit](iOS.Xcode.PBXCapabilityType.WeatherKit.md) | Definition of the WeatherKit capability requirements. |
| [WirelessAccessoryConfiguration](iOS.Xcode.PBXCapabilityType.WirelessAccessoryConfiguration.md) | Definition of the Wireless Accessory Configuration capability requirements. |

### Properties

| Property | Description |
| --- | --- |
| [frameworks](iOS.Xcode.PBXCapabilityType-frameworks.md) | Specifies frameworks required by the capability. |
| [optionalFramework](iOS.Xcode.PBXCapabilityType-optionalFramework.md) | Specifies an optional framework a capability may use. |
| [requiresEntitlements](iOS.Xcode.PBXCapabilityType-requiresEntitlements.md) | Specifies if a capability requires entitlements. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PBXCapabilityType](iOS.Xcode.PBXCapabilityType-ctor.md) | This object represents what a capability changes in the PBXProject file. |
