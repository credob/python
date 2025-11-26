class Television:
    """

    Television class that shows power on and off, volume,
    channel scroll, and mute.
    """
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self) -> None:
        """
        Constructor for Television class.
        """

        self.__status: bool = False
        self.__muted: bool =  False

        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        Power on the television channel.
        Turning off the TV will unmute it.
        """
        self.__status = not self.__status

        if not self.__status:
            self.__muted = False

    def channel_up(self) -> None:
        """
        Channel number increases by 1.
        Wraps back to MIN_CHANNEL if MAX_CHANNEL is passed.

        """

        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL

    def channel_down(self) -> None:
        """
        Channel number decreases by 1.
        Wraps back to MAX_CHANNEL if MIN_CHANNEL is passed.
        """

        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL


    def mute(self) -> None:
        """
        Toggle mute of the television.
        """

        if self.__status:
            self.__muted = not self.__muted

    def volume_up(self) -> None:
        """
        Volume increases by 1.
        Must be below MAX_VOLUME.
        """

        if self.__status:
            if self.__muted:
                self.__muted = False

            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1


    def volume_down(self) -> None:
        """
        Volume decreases by 1.
        Must be above MIN_VOLUME.
        """

        if self.__status:
            if self.__muted:
                self.__muted = False
                
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        """
        String representation of the television object.
        """

        if self.__muted:
            display_vol = 0
        else:
            display_vol = self.__volume

        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {display_vol}"
