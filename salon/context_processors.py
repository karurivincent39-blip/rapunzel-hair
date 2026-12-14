BOOKING_URL = "https://www.fresha.com/a/rapunzel-hair-affair-salon-nairobi-1st-floor-soin-shopping-arcade-westlands-road-ccx9cu9t/booking?menu=true"


def salon_info(request):
    return {
        "SALON": {
            "name": "Rapunzel Hair Affair",
            "phone": "+254 722 833 465",
            "phone_link": "+254722833465",
            "email": "rapunzelhairaffair@gmail.com",
            "address": "1st floor, Soin Arcade, Westlands, Nairobi",
            "hours": "Open 24 hours, 7 days a week",
            "facebook": "https://www.facebook.com/RapunzelHairAffair",
            "x": "https://x.com/RapunzelHairAff",
            "tiktok": "https://www.tiktok.com/@rapunzelhairaffair",
            "booking_url": BOOKING_URL,
        }
    }
