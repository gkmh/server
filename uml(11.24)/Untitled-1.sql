CREATE TABLE "member" (
  "mid" NUMBER(10),
  "username" VARCHAR2(255) NOT NULL UNIQUE,
  "password" VARCHAR2(255) NOT NULL,
  PRIMARY KEY ("mid")
);

CREATE TABLE "phonebook" (
  "pbid" NUMBER(10),
  "name" VARCHAR2(255) NOT NULL,
  "phone" VARCHAR2(255) NOT NULL,
  "email" VARCHAR2(255) NOT NULL,
  "address" VARCHAR2(255) NOT NULL,
  "etc" VARCHAR2(255),
  "created_at" TIMESTAMP NOT NULL,
  "updated_at" TIMESTAMP,
  "mid" NUMBER(10) NOT NULL,
  PRIMARY KEY ("pbid")
);

ALTER TABLE "phonebook" ADD CONSTRAINT "fk_phonebook_mid"
  FOREIGN KEY ("mid") REFERENCES "member" ("mid");

COMMENT ON TABLE "member" IS '회원';

COMMENT ON TABLE "phonebook" IS '전화번호부';
