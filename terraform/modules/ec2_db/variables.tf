variable "ami" {}
variable "instance_type" {}
variable "key_name" {}
variable "sg_id" {}
variable "subnet_id" {}

variable "postgres_user" {}
variable "postgres_password" {
    sensitive = true
}
variable "postgres_db" {}

variable "volume_size" {
    default = 20
}
