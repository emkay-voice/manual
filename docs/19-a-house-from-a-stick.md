# 19. A house from a stick

## The idea

An [Emkay Home](08-emkay-home.md) on a machine of its own, without a terminal:
you download one file, write it to a card or a stick, and turn the machine on.
Everything is in the file, so the house starts by itself, even without
internet.

It takes about half an hour, and most of that is waiting.

> **Early alpha.** Every image is started and tested before it is published – in a
> virtual machine. We have not tried this one on a real PC or Raspberry Pi yet. Tell us how it goes
> ([If something goes wrong](#if-something-goes-wrong)).

Is it one Emkay with a screen and a voice you want, not a house? Then it is
[chapter 18](18-on-a-device.md).

## What you need

- **A machine that can be on all the time**, with 4 GB of memory: a Raspberry Pi
  4 or 5, or a PC – an old one is fine.
- **An SD card, a USB stick or a disk of 32 GB or more.** On a smaller one the
  house runs, but it can't be updated.
- **A network cable** to your router, if you can. Wi-Fi works too.
- A computer to write the card or stick on.

The machine needs no screen, keyboard or speaker. The Emkays are the house's
ears and voice.

## 1. Download

Go to the [releases page](https://github.com/emkay-voice/emkay-home-bootable/releases)
and take the file for your machine:

| Your machine | The file |
|---|---|
| a Raspberry Pi 4 or 5 | `emkay-home-<version>-raspberry-pi.img.xz` |
| a PC | `emkay-home-<version>-pc.img.xz` |

Don't unpack it. Also get
[Raspberry Pi Imager](https://www.raspberrypi.com/software/) – it writes both
files, the PC's too.

## 2. Write it

**Everything on the card or stick is erased.** Take one you don't need.

Open Raspberry Pi Imager and choose your Raspberry Pi. For a PC, choose
**No filtering** at the end of the list.

<img src="../images/pictures/imager-device.png" alt="Raspberry Pi Imager asks for your Raspberry Pi device" width="520">

Under **OS**, go to the end of the list, choose **Use custom**, and pick the
file you downloaded.

<img src="../images/pictures/imager-custom.png" alt="Raspberry Pi Imager's list of operating systems, with Use custom at the end" width="520">

Under **Storage**, choose your card or stick. Look twice: it is the one that is
erased. If Imager offers *Customisation*, you can skip it. Then write, and wait
until it says it is done.

## 3. Turn it on

**A Raspberry Pi:** put the card in, connect the network cable, and then the
power.

**A PC:** connect the network cable, put the stick in, and start the PC from
it. Most PCs start from their own disk until you tell them otherwise: turn it
on and press **F12** (on some it is F11, F9 or Esc) again and again until a
list comes up, and choose the USB stick. Secure Boot can stay on.

On a phone or computer in the same home, open **http://emkay-home.local**:

<img src="../images/pictures/house-first-page.png" alt="The house's first page: The house is waking up" width="260">

The page is in your own language, and goes on by itself when the house is
ready.

*Page not found?* Some Android phones don't know `.local` names. Try a
computer, or connect a screen to the machine: it shows the house's address and
a QR code.

### No cable? Wi-Fi

After about a minute without a network, the machine opens a Wi-Fi of its own,
**Emkay Home setup**. Join it with your phone, and a page opens where you pick
your own Wi-Fi and type its password. Then put your phone back on your own
Wi-Fi.

<img src="../images/pictures/house-wifi.png" alt="Which Wi-Fi should the house use? A list of networks" width="260">

### A PC: on the stick, or on its disk?

Started from a stick, the page asks where the house should live. **On the USB
stick** changes nothing on the PC, and is good for a try. The PC's own **disk**
is faster and lasts longer – but **everything on it is erased**, Windows and
all your files too.

<img src="../images/pictures/house-where.png" alt="Where should the house live? and: Are you at the PC? Type the four digits you see on the PC's screen" width="540">

So the house asks if you are really there: type the four digits from the PC's
own screen. No screen on it? Press its power button once, briefly. After the
copy, pull out the stick, and the PC starts again from its disk.

## 4. The house is yours

When the house is ready, it asks for its language and a password, and then you
are on [the house page](08-emkay-home.md#the-house-page). Now
[add your first Emkay](08-emkay-home.md#adding-an-emkay): a phone or a tablet,
with a QR code.

From here it is the same Emkay Home as any other. [Chapter 8](08-emkay-home.md)
tells the rest.

## Updates

The house says when there is a new version, under **Updates** on the house
page. You choose when.

An update is a whole new system, written beside the one that runs. The house
then starts on it to try it. If the house comes up, it stays there. If not, it
goes back to the one you had, by itself. Your Emkays, your password, your
settings and the skills you added come along.

It takes a card, stick or disk of 32 GB or more. How it works inside is in the
[technical manual](https://emkay.ai/technical-manual/).

## If something goes wrong

- **Nothing on `emkay-home.local`:** give it five minutes, check the cable, and
  try from a computer.
- **The PC starts Windows:** it didn't start from the stick. Try the boot key
  again, earlier.
- **"Something went wrong" on the page:** the house tries again by itself. If
  it stays, turn the machine off and on.
- **Still stuck?** Ask in
  [Emkay Help](https://github.com/orgs/emkay-voice/discussions/categories/emkay-help),
  and say which machine it is. A picture of its screen helps.

Repo: [emkay-home-bootable](https://github.com/emkay-voice/emkay-home-bootable)
