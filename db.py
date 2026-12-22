from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base , sessionmaker

DATABASE_URL="mysql+pymysql://rS62v5NrrJ7RGhm.root:zxKiYsMtAbkxBcg0@gateway01.ap-northeast-1.prod.aws.tidbcloud.com:4000/test?ssl_mode=VERIFY_IDENTITY&ssl_ca=<CA_PATH>" 
engine=create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "ssl":{
            "ssl":True
        }
    }
)
Base=declarative_base
SessionLocal=sessionmaker(bind=engine)

#connection w db done!