# Matter

The **Matter** integrationIntegrations connect and integrate Home Assistant with your devices, services, and more.[ [Learn more]](https://www.home-assistant.io/getting-started/concepts-terminology/#integrations) allows you to control Matter devices on your local Wi-Fi or ThreadThread is a low-power mesh networking standard that is specifically designed for smart home applications. It is a protocol that defines how devices communicate.[ [Learn more]](https://www.home-assistant.io/integrations/thread/) network.

This page documents the **Matter** integration. To learn more about Matter, refer to [Matter](https://www.home-assistant.io/connectivity/matter/).

For communicating with Matter devices, the Home Assistant integration runs its own “Matter controller” as an app (formerly known as add-on). This Matter Server app runs the controller software as a separate process and connects your Matter network (called Fabric in technical terms) and Home Assistant. The Home Assistant Matter integration connects to this server via a WebSocket connection.

## Supported installation types

It is recommended to run the Matter app (formerly known as Matter add-on) on Home Assistant OS. This is currently the only supported option. Other installation types are without support and at your own risk.

If you run Home Assistant in a container, you can run a Docker image of the [Matter server](https://github.com/matter-js/matterjs-server). The requirements and instructions for your host setup are described on that GitHub page.

## Matter cameras

Home Assistant supports cameras that use Matter 1.5 or later. Camera support requires the Matter Server app 9.3.0 or newer. If you run the Matter server in a container, use [Matter Server](https://github.com/matter-js/matterjs-server) 1.5.0 or newer.

After you add a Matter camera, you can watch its live video, take snapshots, and use the camera in your dashboards and automations, like any other camera in Home Assistant. The live video is streamed with WebRTC, directly between your browser and the camera. When privacy mode is turned on in the camera, the camera entity shows as off.

If your camera supports two-way audio, you can also talk through it. For the steps, refer to [Talking through a Matter camera](https://www.home-assistant.io#talking-through-a-matter-camera).

## Adding a Matter device to Home Assistant

Each Matter network is called a fabric. Each home automation controller that controls Matter devices has its own “fabric”. You can add devices directly to the fabric of your Home Assistant instance, or share them from another fabric (for example from Google or Apple) to Home Assistant’s fabric. We’re going to explore all these options below.

The following diagram provides an overview of the steps involved in adding a Matter device, depending on whether your device is new or already in use on another platform, and whether it uses Wi-Fi or Thread.

Note: The section below mentions third-party Thread border routers such as the Nest Hub (2nd Gen) or the HomePod Mini. This doesn’t mean you have to add your devices to these ecosystems. Home Assistant only uses them to access the Thread radio network. The communication between the Home Assistant Matter controller and your Matter devices is encrypted. The Thread border router passes the data along. It cannot read its content.

### Prerequisites

Make sure you have all these components ready before trying to add a Matter device to Home Assistant.

#### Prepare Home Assistant

- Make sure you have the latest version of Home Assistant
[installed](https://www.home-assistant.io/installation/). - In Home Assistant, have the Matter integration installed.
- Go to
.**Settings**>**Devices & services** - Add the
**Matter**integration. - When prompted to
**Select the connection method**:- If you run Home Assistant OS in a regular setup: select
**Submit**.- This will install the official Matter Server app for Home Assistant.
- Note that the official Matter Server app for Home Assistant is not supported on 32-bit platforms.

- If you are already running the Matter server in another Home Assistant app or a custom container:
- Deselect the checkbox, then select
**Submit**. - In the next step, provide the URL to your Matter server.

- Deselect the checkbox, then select

- If you run Home Assistant OS in a regular setup: select

- Go to

#### Check logos on the device

- On the device packaging, check for both the Matter logo and for either the Wi-Fi or the ThreadThread is a low-power mesh networking standard that is specifically designed for smart home applications. It is a protocol that defines how devices communicate.
[[Learn more]](https://www.home-assistant.io/integrations/thread/)logo. - Check if the QR code or the numeric setup code is on the device.
- If you reset your device you’ll need the QR code
*or*numeric setup code to commissionIn the context of Matter devices,*commissioning*is the process of adding a device to a Matter controller. It is the equivalent of pairing a device in Zigbee or Z-Wave.[[Learn more]](https://www.home-assistant.io/integrations/matter/)that device again! Without this information, commissioning won’t be possible. - If the QR code or the numeric setup code is only in accompanied documentation, it is a good practice to snap a picture of the QR code and/or numeric setup code as a backup, ideally along with the device for reference, and store it in a safe place.

- If you reset your device you’ll need the QR code

#### Prepare Android or iPhone

- Have either an Android or iPhone ready and Bluetooth enabled. For information why Bluetooth is required, refer to the section on
[Bluetooth used during commissioning](https://www.home-assistant.io/connectivity/matter/#bluetooth-used-during-commissioning):-
**Android**:- At a minimum, have Android version 8.1. Recommended is version 12 or higher.
- Have the latest version of the Home Assistant Companion app, installed from the Play Store (full version).
- Set the Home Assistant Companion app’s
**Location**permission to**Allow all the time**. During commissioning, the Google Matter UI takes the foreground and the Companion App runs in the background. Android restricts Wi-Fi SSID access for background apps when Location is set to “While using the app,” which can cause commissioning to fail. - If you are using ThreadThread is a low-power mesh networking standard that is specifically designed for smart home applications. It is a protocol that defines how devices communicate.
[[Learn more]](https://www.home-assistant.io/integrations/thread/): Make sure there is a Thread border router device (Nest Hub (2nd Gen) or Nest Wi-Fi Pro or Home Assistant with the Home Assistant OpenThread Border Router app) present in your home network.- If you are using OpenThread (for Connect ZBT-1, ZBT-2, or SkyConnect) as border router, make sure you followed the steps in the
[Thread documentation](https://www.home-assistant.io/integrations/thread#turning-home-assistant-into-a-thread-border-router).

- If you are using OpenThread (for Connect ZBT-1, ZBT-2, or SkyConnect) as border router, make sure you followed the steps in the

-
**iPhone**- Have the iOS version 16 or higher
- Have the latest version of the Home Assistant Companion app installed.
- If you are using ThreadThread is a low-power mesh networking standard that is specifically designed for smart home applications. It is a protocol that defines how devices communicate.
[[Learn more]](https://www.home-assistant.io/integrations/thread/): Make sure there is a Thread border router device (HomePod Mini or V2, Apple TV 4K or Home Assistant with the Home Assistant OpenThread Border Router app) present in your home network.- If you are using OpenThread (for Connect ZBT-1, ZBT-2, or SkyConnect) as border router, make sure you followed the steps in the
[Thread documentation](https://www.home-assistant.io/integrations/thread#turning-home-assistant-into-a-thread-border-router).

- If you are using OpenThread (for Connect ZBT-1, ZBT-2, or SkyConnect) as border router, make sure you followed the steps in the


-
- Make sure the phone is in close range of the border router and your device.
- If you are adding a Wi-Fi-based Matter device: Matter devices often use the 2.4 GHz frequency for Wi-Fi. For this reason, make sure your phone is in the same 2.4 GHz network where you want to operate your devices.

### To add a new device using the iOS Companion app

This guide describes how to add a new device. This will use the Bluetooth connection of your phone to add the device.

- Open The Home Assistant app on your phone.
- Go to
.**Settings**>**Connectivity**>**Matter** - Select the
**Add device**button. - In the dialog, select
**No. It’s new.** - Scan the QR-code of the Matter device with your phone camera or select
**More options…**to manually enter the Commission code. - Select
**Add to Home Assistant**.- This starts the commissioning process which may take a few minutes.

- If you’re adding a test board or beta device, you might get a prompt about an
**Uncertified Accessory**. In this dialog, select**Add Anyway**. - If prompted, enter a custom
**Accessory Name**.- You can type whatever you like here.
- This is an internal reference for iOS. It won’t be visible in Home Assistant.
- After entering a name, select
**Continue**.

- Once the process is complete, select
**Done**.- In Home Assistant, the
**Device added**dialog opens. Optionally, enter a name and select an area for the device. - Select
**Finish**, or**Skip and finish**if you didn’t change anything. - You are now redirected to the device page within Home Assistant. It is ready for use.

- In Home Assistant, the

### To add a new device using the Android Companion app

This guide describes how to add a new device. This will use the Bluetooth connection of your phone to add the device.

- Open The Home Assistant app on your phone.
- Power up the device by plugging it in or add a battery. Most devices will now go into pairing mode.
- For some devices, you need to enable a pairing mode (like you do with Z-Wave or Zigbee device).
- The instructions on how to set the device in pairing mode can usually be found in the device documentation.

- For some devices, at this point, your phone shows a pop-up, prompting you to
**Scan the QR code**.- Scan the QR code.
- When prompted to
**Choose an app**, make sure to select Home Assistant. - Once the process is complete, select
**Done**, then select**Add device**.

- If you did not see a pop-up, go to
.**Settings**>**Connectivity**>**Matter**- Select the
**Add device**button. - In the dialog, select
**No. It’s new.** - Scan the QR-code of the Matter device with your phone camera or select
**Setup without QR-code**to manually enter the commission code.- This starts the commissioning process which may take a few minutes.

- If you’re adding a test board (e.g. ESP32 running the example apps) and commissioning fails, you might need to take some actions in the Google Developer console, have a look at any instructions for your test device.
- Once the process is complete, select
**Done**.

- Select the
- In Home Assistant, the
**Device added**dialog opens. Optionally, enter a name and select an area for the device.- Select
**Finish**, or**Skip and finish**if you didn’t change anything. - You are now redirected to the device page within Home Assistant. It is ready for use.

- Select

### Troubleshooting the installation

Check these steps if you are experiencing issues when trying to add a Matter device using the Home Assistant Companion app on your Android phone.

#### Symptom

While trying to add the Matter device, I get an error stating that *Matter is currently unavailable*.

#### Remedy

This could mean that not all required Matter modules that are needed by the Home Assistant Companion App have been downloaded yet. Try the following steps:

- Wait up to 24 hours for the Google Play Services to download the necessary Matter modules.
- Make sure the requirements listed in the
[prerequisites](https://www.home-assistant.io#prerequisites)are met. This includes meeting the minimum system requirements:-
**Android**:- Minimum version is 8.1. Recommended is version 12 or higher.
- More issues have been reported by people using older Android versions.

- Use a regular, Google-account Android setup. No alternative Android versions.
- Make sure the Google Play Services are all up to date.

- Minimum version is 8.1. Recommended is version 12 or higher.
-
**iPhone**:- Have the iOS version 16 or higher


-
- Home Assistant Companion app:
- Make sure you installed the (full) version, downloaded from the Play Store.
- Make sure it is the latest version.
- If you only just installed or updated the Home Assistant Companion app:
- Wait.
- It can take a while before the required components are installed in the background.
- Try again after 1 hour to ensure the installation is complete.


- Verify your device meets all requirements to support Matter:
- On your Android device, go to
**Settings**>**Google**>**Devices & Sharing**.- There should be an entry there for
**Matter devices**.

- There should be an entry there for

- On your Android device, go to
- Reinstalling the Home Assistant Companion app.
- Try (re-)installing the Google Home app. Technically, this is not required, but it might trigger another installation attempt of the Matter modules.
- Refer to this
[Troubleshooting Guide from Google](https://developers.home.google.com/matter/verify-services).

## Sharing a device from another platform with Home Assistant

Use one of these methods if your Matter device was added to Apple Home or Google Home and you want to control it from both Apple or Google Home and Home Assistant.

### Prerequisites

- Latest version of the Home Assistant Companion App installed.
- Have the Matter device integrated to Apple Home or Google Home respectively
- In Home Assistant, have the Matter integration installed.
- Go to
.**Settings**>**Devices & services** - Add the
**Matter**integration. - When prompted to
**Select the connection method**:- If you run Home Assistant OS in a regular setup: select
**Submit**.- This will install the official Matter server app.

- If you are running the Matter server in a custom container (not recommended):
- Deselect the checkbox, then select
**Submit**. - In the next step, provide the URL to your Matter server.

- Deselect the checkbox, then select

- If you run Home Assistant OS in a regular setup: select

- Go to

### To share a device from another Matter controller (like Apple or Google Home)

To allow Home Assistant to control the Matter device that has already been added to another Matter controller, like Google Home, follow these steps:

- Open the Home Assistant app on your phone.
- Go to
.**Settings**>**Connectivity**>**Matter** - Select the
**Add device**button. - In the dialog, select
**Yes. It’s already in use.**, then select which controller it is already connected to. For example,**Google Home**. - Follow the instructions given in the dialog.
- Troubleshooting: If Home Assistant fails to add the device, check if you have the Matter integration installed and the latest version of the Companion app.

- Once the device has been added, the
**Device added**dialog opens. Optionally, enter a name and select an area for the device.- Select
**Finish**, or**Skip and finish**if you didn’t change anything. - You are now redirected to the device page within Home Assistant.
- You can now control your device from within Home Assistant, as well as from Google Home.

- Select

### Using a Matter bridge

For some ecosystems, you can add some of their non-Matter devices into Home Assistant via a *Matter bridge*. Examples of Matter bridges are the SwitchBot Hub 2, Aqara Hub M2, Ikea Dirigera, or the Philips Hue Bridge. Using a bridge allows you to keep controlling these devices via their native App, while having them available in Home Assistant at the same time. The Aqara Hub, for example, uses a cloud-based integration. By bridging it into Home Assistant via Matter (instead of using their cloud-based integration), you can make it use local communication.

Home Assistant, as a Matter controller, only supports **control** of Matter devices. Home Assistant is not a bridge itself and it cannot turn existing devices within Home Assistant into Matter compatible devices.

#### How to add a Matter bridge to Home Assistant

How you add a bridge to Home Assistant depends on the device. Check the documentation of that device for the specific steps. In case of SwitchBot Hub 2, for example, you need to enable the Matter-paring mode within the app. It then gives you a pairing code and tells you to set the actual device into pairing mode. You can then add that bridge device to Home Assistant as a Matter device. There is no guarantee that all the devices from that ecosystem can be used in Home Assistant. SwitchBot Hub 2 V1.5, for example, allows you to use curtain, lock, and blind via Matter, but not light.

#### Suggested areas for bridged devices

If your bridge groups its devices into rooms (for example, in the Philips Hue app), Home Assistant uses that grouping to suggest an area for each bridged device the first time it is added. This only happens when a device is created in Home Assistant for the first time, so:

- Devices you already have won’t be moved into an area automatically.
- Moving a device to another room in the bridge’s app afterward does not move it to a different area in Home Assistant.
- A device the bridge adds later only gets an area if it was already placed in a room on the bridge by the time Home Assistant creates it.

You can always change or remove the suggested area afterward; Home Assistant never overrides an area you have already assigned yourself.

#### When not to use a bridge

In some cases, bridging devices into Home Assistant via Matter might not bring you benefits. So far, the Philips Hue Bridge, for example, supports Matter, but Matter only supports a limited set of features. The native Home Assistant integration of Philips Hue comes with a wide variety of features. It also runs locally. You would not gain anything by adding your Philips Hue devices to Home Assistant via Matter bridging. On the contrary, you would lose some of the features.

## Sharing a device across platforms

Follow these steps if you have added a Matter device to Home Assistant and you want to make it available in an other platform, such as Google Home or Apple Home.

- Go to
and select**Settings**>**Connectivity**>**Matter****Devices**. - From the list of devices, select the device you want to share.
- Select
**Share device**, then in the dialog, select**Share device**again.- There is no need to press a hardware button on the device to set it to commissioning mode.

- To join the device to the other platform, in their app, scan the QR code or enter the sharing code.
- In the Home Assistant Companion app, you can instead select
**Add to Apple Home**(iOS) or**Share with app**(Android,`full`

flavor only), if shown. This adds the device directly, with its Home Assistant name.

- In the Home Assistant Companion app, you can instead select
- Follow the instructions in their app. Once the process is complete, you can see that the device is shared in Home Assistant:
- Next to the
**Share device**button, select the three dotsmenu, then **Manage fabrics**. - In the list there, the new platform should be listed.
- For example, if you shared it with Google Home, it lists
**Google LLC**.

- Next to the

## Removing a device from a Matter controller

Follow these steps if you want to remove a device from a particular Matter controller.

- Go to
and select**Settings**>**Connectivity**>**Matter****Devices**. - From the list of devices, select the device you want to remove from a controller.
- In the
**Device info**section, next to**Share device**, select the three dotsmenu. Then, select **Manage fabrics**. - From the list, remove the controller of interest.
- If you want to remove Apple Home, also remove the Apple Keychain entry.

- If you want to remove the device from Home Assistant itself, select the three dots
menu and select **Delete**.

## About Matter device information

The device information section provides some diagnostic information of a device.

- To view the device details, go to
and select**Settings**>**Connectivity**>**Matter****Devices**. - From the list of devices, select the device you want to look at.


This section provides a bit more information on some of the categories:

**Network type**: Shows which network type the device belongs to. For example, Thread or Wi-Fi.

**Device type**: There are 4 device types:

-
**End device**: End device that always keeps its radio on. Typically these devices are not battery-powered. -
**Sleepy end device**: non-routing end device. Normally sleeping, wakes on occasion to check for messages. Typically battery-powered. -
**Routing end device**: End device that always keeps its radio on and can route traffic for other, routing and non-routing end devices. **Bridge**

**Network name**: Name of the network the device joined when it was commissioned.

**IP addresses**: Typically more than one IPv6 address is shown: link local, unique local, and global unicast. In some cases a device also supports IPv4. In that case there will also be listed an IPv4 address here.

## Devices with several outlets

Some Matter devices, such as power strips and dual plugs, have several outlets.
Home Assistant shows each outlet as a separate [child device](https://www.home-assistant.io/docs/configuration/customizing-entities/#parent-and-child-devices) when one set of labels reported by the device gives every outlet a different name, such as Top and Bottom.
When the device cannot supply distinct names for all outlets from a single set of labels, Home Assistant groups the outlets on the main device.
This feature applies to plug-in outlets on devices connected directly to Home Assistant through Matter.

When Home Assistant can link a power or energy sensor to a single outlet, the sensor appears on that outlet’s child device. Sensors that measure the whole device or several outlets together stay on the main device.

You can rename each child device and assign it to its own areaAn area in Home Assistant is a [logical grouping](https://www.home-assistant.io/docs/organizing/) of devices and entities that represents a room or space in your home, such as the living room, kitchen, or garage.[ [Learn more]](https://www.home-assistant.io/docs/organizing/areas/).
By default, the full entity name starts with the parent device’s name.
If you assign the child device directly to an area, Home Assistant leaves out the parent device’s name.

## Talking through a Matter camera

Prerequisites:

- A
[Matter camera](https://www.home-assistant.io#matter-cameras)that supports two-way audio. - Home Assistant opened over HTTPS. Browsers only allow microphone access over a secure connection.

To talk through the camera:

- Go to
and turn on the**Settings**>**System**>**Labs****Two-way audio**preview feature. - Open the camera’s live view and select
**Start talking**. - If your browser asks for microphone access, allow it.
- To stop, select
**Stop talking**.

## Viewing your Matter network map

The network map is an interactive visualization of all your Matter devices and how they reach Home Assistant. It can help you find devices with a weak connection, or devices that are offline.

### Prerequisites

- Administrator rights in Home Assistant.
- The Matter Server app 9.2.0 or newer. If you run the Matter server yourself, you need version 1.4.0 or newer.

### To view your Matter network map

- Go to
.**Settings**>**Connectivity**>**Matter** - Under
**My network**, select**Show map**.- The map shows Home Assistant in the middle, with your Matter devices around it. For what the shapes and lines mean, refer to
[About the Matter network map](https://www.home-assistant.io#about-the-matter-network-map). - The map updates by itself when your network changes.
- If the map shows
**No network topology data is available yet.**, Home Assistant has not received network details from your devices yet. - If the map shows
**The connected Matter server does not support network topology.**, update the Matter Server app to 9.2.0 or newer. If you run the Matter server yourself, update it to version 1.4.0 or newer.

- The map shows Home Assistant in the middle, with your Matter devices around it. For what the shapes and lines mean, refer to
- To see the details of a device or a connection, point to it or select it.
- For a device, you see details such as its role, its network, whether it is online, its area, and when it was last seen.
- For a connection, you see the network type and the signal strength, for each direction when it is available. For a connection that is only known from the routing table of a Thread device, you see its overall signal strength and
**Learned from routing table**instead.

- To open the page of a Matter device that is added to Home Assistant, select it on the map. Border routers, Wi-Fi access points, and unknown devices do not have a device page.
- To find a device, enter its name, manufacturer, model, or node ID in the search field.
- If the map seems outdated, select
**Refresh topology**. - Home Assistant then reads the network details from every online Matter device. This can take a few seconds.
- Use it only when needed, because it sends a request to each of your devices.


### About the Matter network map

How Home Assistant reaches your Matter devices depends on the network they use:

-
**Thread devices**through a Thread border router. The Thread devices form a mesh network, where routers pass messages on for other devices. -
**Wi-Fi devices**through a Wi-Fi access point. -
**Ethernet devices**through your wired network. The map shows these devices without a connection.

The legend on the map shows what each shape stands for. The colors below are those of the default theme:

-
(blue square) **Home Assistant**: the center of the map. -
(purple square) **Border router**: a Thread border router that connects your Thread network to your home network. -
(orange square) **Wi-Fi access point**: the access point that your Wi-Fi devices connect to. -
(cyan circle) **Router**: a Thread device that can pass messages on for other devices. The router that leads the Thread network has an extra outline. -
(teal circle) **End device**: a device that does not pass messages on for other devices. -
(red circle) **Offline**: a device that is currently not reachable. -
(gray circle) **Unknown devices**: Thread devices that your Matter devices see as neighbors, but that are not added to Home Assistant. For example, a device of another platform on the same Thread network. Some border routers can show up both as a border router and as an unknown device.

The lines between devices show how they connect, and how well they can reach each other:

-
(purple line): a Thread connection. -
(orange line): a Wi-Fi connection. -
(thick line): a thicker line means a stronger signal. The details of a connection show the signal as **Strong**,**Medium**,**Weak**, or**Unknown**when there is no measurement, together with the LQI or RSSI value when it is available. -
(dashed line): the signal was only seen in one direction, it differs between the two directions, or one of the devices is offline or unknown. -
(dotted line): the connection is only known from the routing table of a Thread device. Its details show **Learned from routing table**.

A connection without any recent signal is not drawn. A device that has no known route to Home Assistant is shown without a connection.

## Matter OTA device updates

The Matter protocol supports OTA (Over-the-Air) software updates. But the OTA software update is an optional feature for Matter devices, so not all Matter devices implement it. Home Assistant creates an update entity for every Matter device which does support Matter updates.

The CSA operates a Distributed Compliance Ledger (DCL) which provides metadata for firmware updates. By default, the Matter update entities check the DCL every 12 hours for updates. If you want to force an update check, use the `homeassistant.update_entity`

[action](https://www.home-assistant.io/integrations/homeassistant/), with the update entity as the target. For example, Eve, Heiman, IKEA, insta, and Nanoleaf are using the DCL to provide updates. It is expected that in future, more and more firmware updates become available through the DCL.

Notification of an OTA update for a Matter device

Home Assistant Matter updates currently don’t work for Thread devices on a Thread network with (any) Apple border routers. Instead, you’ll typically see a “Target node did not process the update file” error. Apple border routers don’t forward the mDNS packets needed to discover the update provider on the Home Assistant end. The Apple Home ecosystem might offer updates from their end as an alternative (for example, for Eve devices).

## List of actions

The Matter integrationIntegrations connect and integrate Home Assistant with your devices, services, and more.[ [Learn more]](https://www.home-assistant.io/getting-started/concepts-terminology/#integrations) provides the following actions. Each link below opens a dedicated page with examples, parameters, and a step-by-step UI walkthrough.

-
[Clear lock credential](https://www.home-assistant.io/actions/matter.clear_lock_credential/)(`matter.clear_lock_credential`

) Removes a credential, such as a PIN, from a Matter lock. -
[Clear lock user](https://www.home-assistant.io/actions/matter.clear_lock_user/)(`matter.clear_lock_user`

) Deletes a user and their credentials from a Matter lock. -
[Get lock credential status](https://www.home-assistant.io/actions/matter.get_lock_credential_status/)(`matter.get_lock_credential_status`

, returns data) Returns the status of a credential slot on a Matter lock. -
[Get lock info](https://www.home-assistant.io/actions/matter.get_lock_info/)(`matter.get_lock_info`

, returns data) Returns the capabilities of a Matter lock. -
[Get lock users](https://www.home-assistant.io/actions/matter.get_lock_users/)(`matter.get_lock_users`

, returns data) Returns all users configured on a Matter lock. -
[Set lock credential](https://www.home-assistant.io/actions/matter.set_lock_credential/)(`matter.set_lock_credential`

, returns data) Adds or updates a credential, such as a PIN, on a Matter lock. -
[Set lock user](https://www.home-assistant.io/actions/matter.set_lock_user/)(`matter.set_lock_user`

) Creates or updates a user on a Matter lock. -
[Boost water heater](https://www.home-assistant.io/actions/matter.water_heater_boost/)(`matter.water_heater_boost`

) Enables boost mode on a Matter water heater for a set duration.

For an overview of every action across all integrations, see the [actions reference](https://www.home-assistant.io/actions/).

## Automate on a button press

You have a device that takes button presses as inputs (such as a Tuo Smart Button, VTM31SN dimmer by Inovelli, or the Matter Pushbutton Module by Innovation Matters) and now want to trigger an automation based on that button press. To learn how to create an automation triggered by a button press, refer to this [tutorial](https://www.home-assistant.io/integrations/event/#automating-on-a-button-press).

## Experiment with Matter using a ESP32 dev board

You do not yet have any Matter-compatible hardware but you do like to try it out or maybe create your own DIY Matter device? We have [prepared a page for you](https://nabucasa.github.io/matter-example-apps/) where you can easily flash Matter firmware to a supported ESP32 development board. We recommend the M5 Stamp C3 device running the Lighting app.

NOTE for Android users: You need to follow the instructions at the bottom of the page to add the test device to the Google developer console, otherwise commissioningIn the context of Matter devices, *commissioning* is the process of adding a device to a Matter controller. It is the equivalent of pairing a device in Zigbee or Z-Wave.[ [Learn more]](https://www.home-assistant.io/integrations/matter/) will fail. iOS users will not have this issue but they will get a prompt during commissioningIn the context of Matter devices, *commissioning* is the process of adding a device to a Matter controller. It is the equivalent of pairing a device in Zigbee or Z-Wave.[ [Learn more]](https://www.home-assistant.io/integrations/matter/) asking if you trust the development device.

- Make sure you use Google Chrome or Microsoft Edge browser.
- Open
[https://nabucasa.github.io/matter-example-apps/](https://nabucasa.github.io/matter-example-apps/) - Attach the ESP32 device using a USB cable.
- Select the radio button next to the example you like to set up, in case of an M5 Stamp, click
**Lighting app for M5STAMP C3**. - Select
**Connect**. - In the popup dialog that appears, choose the correct serial device. This will usually be something like “cu-usbserial” or alike.
- Click
**Install Matter Lighting app example**and let it install the firmware on the device. This will take a few minutes. - Once the device is flashed with the Matter firmware, connect to the device again but this time choose
**Logs & console**. - You are presented with a console interface where you see live logging of events. This is an interactive shell where you can type commands. For a list of all commands, type
**matter help**and press enter. - To add the device, we need the QR code. In the console, type in
`matter onboardingcodes ble`

and copy/paste the URL into your browser. - Use the QR code to add the device using one of the above instructions on your phone, e.g. using the Home Assistant Companion app.

## Troubleshooting

### Downloading diagnostics

When you report an issue with a Matter device, you’re usually asked for a diagnostics file. The Matter integration supports diagnostics at both the integration and device level.

To download integration-level diagnostics:

- Go to
.**Settings**>**Devices & services** - On the
**Matter**integration card, select the three dotsmenu, and then select **Download diagnostics**.

To download device-level diagnostics:

- Go to
and select the**Settings**>**Devices & services****Matter**integration. - Select the device you want diagnostics for.
- Select the three dots
menu, and then select **Download diagnostics**.

The diagnostics file contains device attributes, cluster data, and network information with sensitive data redacted. For more general information, see [Download diagnostics](https://www.home-assistant.io/docs/configuration/troubleshooting/#download-diagnostics).

### General recommendations

-
Using Thread-based Matter devices in Home Assistant requires Home Assistant OS version 10 and above. Home Assistant OS with the Home Assistant Matter Server app is the supported path for using Matter with Home Assistant. Running Matter Server as a standalone Docker container is unsupported, but we provide

[documentation](https://github.com/matter-js/matterjs-server/blob/main/docs/docker.md)including a description of the host and networking requirements. -
To use ThreadThread is a low-power mesh networking standard that is specifically designed for smart home applications. It is a protocol that defines how devices communicate.

[[Learn more]](https://www.home-assistant.io/integrations/thread/)devices you will need a ThreadThread is a low-power mesh networking standard that is specifically designed for smart home applications. It is a protocol that defines how devices communicate.[[Learn more]](https://www.home-assistant.io/integrations/thread/)network with at least one Thread border router in your network nearby the ThreadThread is a low-power mesh networking standard that is specifically designed for smart home applications. It is a protocol that defines how devices communicate.[[Learn more]](https://www.home-assistant.io/integrations/thread/)device(s). Apple users, for example, need the Apple TV 4K or the HomePod Mini, while Google users need a Nest Hub (2nd Gen). Use the Thread integration in Home Assistant to diagnose your ThreadThread is a low-power mesh networking standard that is specifically designed for smart home applications. It is a protocol that defines how devices communicate.[[Learn more]](https://www.home-assistant.io/integrations/thread/)network(s). -
Start simple and work from there, keep your network simple and add for example an ESP32 test device. Once that works, move on to the next step or more devices.

-
Realize that you are an early adopter, both on the hardware side and on the software (controller) side so you may run into compatibility issues or features that are still missing. Report any issues you may find and help out others if you find a workaround or tested a device.

-
Make sure IPv6 (multicast) traffic travels freely from your network to the Home Assistant host. There is no requirement to have an IPv6-enabled internet connection or DHCPv6 server. However, IPv6 support has to be enabled on Home Assistant. Go to

, and make sure[Settings > System > Network](https://my.home-assistant.io/redirect/network)**IPv6**is set to**Automatic**or**static**, depending on your network setup. If you’re unsure, use**Automatic**. -
For more detailed information on network configuration, refer to the

[Matter server Docker documentation](https://github.com/matter-js/matterjs-server/blob/main/docs/docker.md).

### I get the message *You need to use the Home Assistant Companion app*

#### Symptom

When you add a new device, you select **Add device**, then **No. It’s new.** Instead of starting the setup, the dialog shows **You need to use the Home Assistant Companion app on your mobile phone to add Matter devices.**

#### Cause: Home Assistant is open in a browser

Adding a new Matter device only works in the Home Assistant Companion app. It is not available in the browser.

#### Remedy

Open the Home Assistant Companion app on your phone or tablet and add the device from there.

#### Cause: The app can’t add Matter devices on your phone or tablet

You see this message in the Companion app, but your phone, tablet, or app version doesn’t meet the requirements for adding Matter devices.

#### Remedy

Make sure the requirements listed in the [prerequisites](https://www.home-assistant.io#prerequisites) are met. This includes meeting the minimum system requirements:

-
**Android**:- Minimum version is 8.1. Recommended is version 12 or higher.
- More issues have been reported by people using older Android versions.

- Android Automotive is not supported.
- Install the app from the Google Play Store. Versions of the app without Google Play services, such as the version from F-Droid, can’t add Matter devices.
- Make sure the Google Play Services are all up to date.

- Minimum version is 8.1. Recommended is version 12 or higher.
-
**iPhone or iPad**:- Minimum version is iOS or iPadOS 16.4.
- The Mac app can’t add Matter devices. Use an iPhone or iPad instead.


### When trying to commission using Android, I get an error “Matter is unavailable”

Refer to the steps under [Troubleshooting the installation](https://www.home-assistant.io#troubleshooting-the-installation).

### Android: stuck at “Checking network connectivity”

#### Symptom

You are trying to commissionIn the context of Matter devices, *commissioning* is the process of adding a device to a Matter controller. It is the equivalent of pairing a device in Zigbee or Z-Wave.[ [Learn more]](https://www.home-assistant.io/integrations/matter/) a Matter device using an Android phone. During that process, you see the “Checking network connectivity” message and never get past that.

#### Remedy

-
Make sure the requirements listed in the

[prerequisites](https://www.home-assistant.io#prerequisites)are met. -
This includes meeting the minimum system requirements for

**Android**:- Minimum version is 8.1. Recommended is version 12 or higher.
- More issues have been reported by people using older Android versions.
- Use a regular, Google-account Android setup. No alternative Android versions.
- Make sure the Google Play Services are all up to date.


- Minimum version is 8.1. Recommended is version 12 or higher.
-
If you are adding a ThreadThread is a low-power mesh networking standard that is specifically designed for smart home applications. It is a protocol that defines how devices communicate.

[[Learn more]](https://www.home-assistant.io/integrations/thread/)-based Matter device, make sure the phone is in close range of the border router and your device. -
If you are adding a Wi-Fi-based Matter device:

- Matter devices often use the 2.4 GHz frequency for Wi-Fi.
- Make sure your phone is in the same 2.4 GHz network where you want to operate your devices.


### Error “this device requires a border router”

#### Symptom

While trying to add a Matter device with your Home Assistant Companion app, you get the error “this device requires a border router”.

#### Cause

To add a Matter device which is based on the ThreadThread is a low-power mesh networking standard that is specifically designed for smart home applications. It is a protocol that defines how devices communicate.[ [Learn more]](https://www.home-assistant.io/integrations/thread/) radio protocol, you need a Thread border routerA Thread border router forwards data packets between your local network and the Thread network. This enables smart home devices within a Thread network to communicate with IPv6-capable devices in your local network. A Thread border router is connected to your network either via Wi-Fi or Ethernet and uses its radio frequency (RF) radio to communicate with the Thread mesh network. In case of Matter, the data that is forwarded is encrypted. Examples of Thread border routers are the Nest Hub (2nd gen), the HomePod mini, and the Home Assistant Connect ZBT-2 together with the OpenThread Border Router app.[ [Learn more]](https://www.home-assistant.io/connectivity/thread/#about-thread-border-routers) near the device and your phone needs to know the credentials of your (newly created) Thread network.

#### Remedy

Set up a Thread border routerA Thread border router forwards data packets between your local network and the Thread network. This enables smart home devices within a Thread network to communicate with IPv6-capable devices in your local network. A Thread border router is connected to your network either via Wi-Fi or Ethernet and uses its radio frequency (RF) radio to communicate with the Thread mesh network. In case of Matter, the data that is forwarded is encrypted. Examples of Thread border routers are the Nest Hub (2nd gen), the HomePod mini, and the Home Assistant Connect ZBT-2 together with the OpenThread Border Router app.[ [Learn more]](https://www.home-assistant.io/connectivity/thread/#about-thread-border-routers) and synchronize the credentials from Home Assistant to your Android device:

- Follow the steps on
[Turning Home Assistant into a Thread border router](https://www.home-assistant.io/integrations/thread#turning-home-assistant-into-a-thread-border-router). - Make sure to Sync the Thread credentials as described in step 3.

### Error “Target node did not process the update file”

#### Symptom

You are trying to update a Matter over Thread device via Home Assistant and see the error “Target node did not process the update file”.

#### Cause

Over-the-air (OTA) updates of Matter devices from Home Assistant are not supported with an Apple Thread border routerA Thread border router forwards data packets between your local network and the Thread network. This enables smart home devices within a Thread network to communicate with IPv6-capable devices in your local network. A Thread border router is connected to your network either via Wi-Fi or Ethernet and uses its radio frequency (RF) radio to communicate with the Thread mesh network. In case of Matter, the data that is forwarded is encrypted. Examples of Thread border routers are the Nest Hub (2nd gen), the HomePod mini, and the Home Assistant Connect ZBT-2 together with the OpenThread Border Router app.[ [Learn more]](https://www.home-assistant.io/connectivity/thread/#about-thread-border-routers).

#### Remedy

-
If you only have a Thread border routerA Thread border router forwards data packets between your local network and the Thread network. This enables smart home devices within a Thread network to communicate with IPv6-capable devices in your local network. A Thread border router is connected to your network either via Wi-Fi or Ethernet and uses its radio frequency (RF) radio to communicate with the Thread mesh network. In case of Matter, the data that is forwarded is encrypted. Examples of Thread border routers are the Nest Hub (2nd gen), the HomePod mini, and the Home Assistant Connect ZBT-2 together with the OpenThread Border Router app.

[[Learn more]](https://www.home-assistant.io/connectivity/thread/#about-thread-border-routers)from Apple, you cannot update the device from Home Assistant.- If you want to be able to use OTA updates on these devices, you could add another border router, for example by
[turning Home Assistant into a Thread border router](https://www.home-assistant.io/integrations/thread#turning-home-assistant-into-a-thread-border-router).

- If you want to be able to use OTA updates on these devices, you could add another border router, for example by
-
If you have a mixture of Apple and other Thread border routersA Thread border router forwards data packets between your local network and the Thread network. This enables smart home devices within a Thread network to communicate with IPv6-capable devices in your local network. A Thread border router is connected to your network either via Wi-Fi or Ethernet and uses its radio frequency (RF) radio to communicate with the Thread mesh network. In case of Matter, the data that is forwarded is encrypted. Examples of Thread border routers are the Nest Hub (2nd gen), the HomePod mini, and the Home Assistant Connect ZBT-2 together with the OpenThread Border Router app.

[[Learn more]](https://www.home-assistant.io/connectivity/thread/#about-thread-border-routers)such as the Home Assistant[OpenThread border router](https://www.home-assistant.io/connectivity/thread/#openthread-border-routers), follow these steps:- Power down all the Apple Thread border routersA Thread border router forwards data packets between your local network and the Thread network. This enables smart home devices within a Thread network to communicate with IPv6-capable devices in your local network. A Thread border router is connected to your network either via Wi-Fi or Ethernet and uses its radio frequency (RF) radio to communicate with the Thread mesh network. In case of Matter, the data that is forwarded is encrypted. Examples of Thread border routers are the Nest Hub (2nd gen), the HomePod mini, and the Home Assistant Connect ZBT-2 together with the OpenThread Border Router app.
[[Learn more]](https://www.home-assistant.io/connectivity/thread/#about-thread-border-routers). - Wait at least 30 minutes.
- Try again to update the devices from Home Assistant.

- Power down all the Apple Thread border routersA Thread border router forwards data packets between your local network and the Thread network. This enables smart home devices within a Thread network to communicate with IPv6-capable devices in your local network. A Thread border router is connected to your network either via Wi-Fi or Ethernet and uses its radio frequency (RF) radio to communicate with the Thread mesh network. In case of Matter, the data that is forwarded is encrypted. Examples of Thread border routers are the Nest Hub (2nd gen), the HomePod mini, and the Home Assistant Connect ZBT-2 together with the OpenThread Border Router app.

### Unable to commission devices, it keeps giving errors or stops working randomly

#### Symptom

The initial commissioningIn the context of Matter devices, *commissioning* is the process of adding a device to a Matter controller. It is the equivalent of pairing a device in Zigbee or Z-Wave.[ [Learn more]](https://www.home-assistant.io/integrations/matter/) keeps failing, you experience issues with discovering devices, or devices become unavailable randomly.

#### Cause

- The Matter protocol relies on (local) IPv6 and mDNS (multicast traffic) traveling freely in your network.
- Matter is designed for regular residential network setups and may not integrate well with enterprise networking solutions like VLANs, Multicast filtering, and (malfunctioning) IGMP snooping.

#### Remedy

- Make sure that Matter devices that use Wi-Fi (including Thread border routerA Thread border router forwards data packets between your local network and the Thread network. This enables smart home devices within a Thread network to communicate with IPv6-capable devices in your local network. A Thread border router is connected to your network either via Wi-Fi or Ethernet and uses its radio frequency (RF) radio to communicate with the Thread mesh network. In case of Matter, the data that is forwarded is encrypted. Examples of Thread border routers are the Nest Hub (2nd gen), the HomePod mini, and the Home Assistant Connect ZBT-2 together with the OpenThread Border Router app.
[[Learn more]](https://www.home-assistant.io/connectivity/thread/#about-thread-border-routers)) are on the same VLANs/VLAN as Home Assistant. - Make sure that Matter devices that only use ThreadThread is a low-power mesh networking standard that is specifically designed for smart home applications. It is a protocol that defines how devices communicate.
[[Learn more]](https://www.home-assistant.io/integrations/thread/)are joined to Thread networks for which there is at least one Thread border routerA Thread border router forwards data packets between your local network and the Thread network. This enables smart home devices within a Thread network to communicate with IPv6-capable devices in your local network. A Thread border router is connected to your network either via Wi-Fi or Ethernet and uses its radio frequency (RF) radio to communicate with the Thread mesh network. In case of Matter, the data that is forwarded is encrypted. Examples of Thread border routers are the Nest Hub (2nd gen), the HomePod mini, and the Home Assistant Connect ZBT-2 together with the OpenThread Border Router app.[[Learn more]](https://www.home-assistant.io/connectivity/thread/#about-thread-border-routers)connected to the Home Assistant LAN. - Investigate your network topology.
- For instance, a setting on your router or Wi-Fi access point to “optimize” multicast traffic can harm the (discovery) traffic from Matter devices. Keep this in mind when you experience issues trying to add or control Matter devices.
- To avoid issues, try to keep your network topology as simple and flat as possible.