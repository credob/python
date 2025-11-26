

import pytest
from television import Television

def test_start():
    tv = Television()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"

def test_power():
    tv = Television()
    assert "Power = False" in str(tv)

    tv.power()
    assert "Power = True" in str(tv)

    tv.power()
    assert "Power = False" in str(tv)

def test_mute_when_on_after_volume_increase():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.mute()
    assert "Power = True, Channel = 0, Volume = 0" in str(tv)


def test_mute_when_on_unmuted():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.mute()
    tv.mute()
    assert "Volume = 1" in str(tv)


def test_mute_when_off_and_muted():
    tv = Television()
    tv.mute()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_mute_when_off_and_unmuted():
    tv = Television()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_channel_up_when_off():
    tv = Television()
    tv.channel_up()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_channel_up_when_on():
    tv = Television()
    tv.power()
    tv.channel_up()
    assert "Channel = 1" in str(tv)


def test_channel_up_wrap_past_max():
    tv = Television()
    tv.power()
    assert "Channel = 0" in str(tv)
    tv.channel_up()
    tv.channel_up()
    assert "Channel = 2" in str(tv)
    tv.channel_up()
    tv.channel_up()
    assert "Channel = 0" in str(tv)


def test_channel_down_when_off():
    tv = Television()
    tv.channel_down()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_channel_down_wrap_past_min():
    tv = Television()
    tv.power()
    tv.channel_down()
    assert "Channel = 3" in str(tv)


def test_volume_up_when_off():
    tv = Television()
    tv.volume_up()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_volume_up_when_on():
    tv = Television()
    tv.power()
    tv.volume_up()
    assert "Volume = 1" in str(tv)


def test_volume_up_when_muted_unmutes():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.mute()
    tv.volume_up()
    assert "Volume = 2" in str(tv)


def test_volume_up_past_max():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()
    assert "Volume = 2" in str(tv)
    tv.volume_up()
    assert "Volume = 2" in str(tv)


def test_volume_down_when_off():
    tv = Television()
    tv.volume_down()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_volume_down_when_on():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()
    tv.volume_down()
    assert "Volume = 1" in str(tv)


def test_volume_down_past_min():
    tv = Television()
    tv.power()
    tv.volume_down()
    assert "Volume = 0" in str(tv)


def test_volume_down_when_muted_unmutes():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()
    tv.mute()
    tv.volume_down()
    assert "Volume = 1" in str(tv)


